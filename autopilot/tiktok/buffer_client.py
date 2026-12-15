"""Minimal Buffer API client (GraphQL at https://api.buffer.com + tus uploads at https://uploads.buffer.com).

Based on the official docs:
  getting-started, hosting-media, create-video-post, posts-and-scheduling, api-limits, error-handling.

Safety rules built in:
- The API key lives only in the Authorization header of the session. It is never part of an exception
  message, log line or repr().
- Read requests (queries) are retried on network errors, 5xx, UNEXPECTED and short 429s.
- Write requests (createPost / deletePost) are NEVER retried blindly. If the outcome is unknown
  (timeout, connection drop, 5xx, UNEXPECTED) an UncertainError is raised and the caller must
  reconcile (look the post up) before trying again.
- Uploads may be retried: an unattached asset is deleted by Buffer after 7 days, so a duplicate
  upload costs nothing and can never become a duplicate post.
- Rate limits: the `RateLimit` response header is tracked; requests stop early when the remaining
  15-minute quota falls under `rate_floor`. A 429 is waited out only if Retry-After ≤ max_wait,
  otherwise RateLimited is raised (the docs recommend stopping and reporting for automated agents).
"""
import base64
import json
import random
import re
import time
from pathlib import Path

import requests

from . import config


class BufferError(Exception):
    def __init__(self, message, code=None, retryable=False, details=None):
        super().__init__(message)
        self.code = code
        self.retryable = retryable
        self.details = details or {}


class UncertainError(BufferError):
    """The request may or may not have been applied by Buffer."""


class RateLimited(BufferError):
    def __init__(self, message, retry_after=None, window=None):
        super().__init__(message, code='RATE_LIMIT_EXCEEDED', retryable=True)
        self.retry_after = retry_after
        self.window = window


class MutationFailed(BufferError):
    """Typed GraphQL MutationError (InvalidInputError, LimitReachedError, …): definitely not applied."""


class Enum(str):
    """Marks a GraphQL enum value in a literal (printed without quotes)."""


def gql_literal(v):
    """Serialise a Python value as a GraphQL input literal. Strings use JSON escaping, which is valid GraphQL."""
    if isinstance(v, Enum):
        if not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', v):
            raise ValueError(f'invalid enum value {v!r}')
        return str(v)
    if isinstance(v, bool):
        return 'true' if v else 'false'
    if v is None:
        return 'null'
    if isinstance(v, (int, float)):
        return json.dumps(v)
    if isinstance(v, str):
        return json.dumps(v, ensure_ascii=False)
    if isinstance(v, (list, tuple)):
        return '[' + ', '.join(gql_literal(x) for x in v) + ']'
    if isinstance(v, dict):
        parts = []
        for k, x in v.items():
            if not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', k):
                raise ValueError(f'invalid field name {k!r}')
            parts.append(f'{k}: {gql_literal(x)}')
        return '{' + ', '.join(parts) + '}'
    raise TypeError(f'cannot serialise {type(v).__name__}')


def parse_ratelimit(header):
    """`"15m"; r=98; t=897, "24h"; r=500; t=1000` → {'15m': (98, 897), '24h': (500, 1000)}"""
    out = {}
    for part in (header or '').split(','):
        m = re.search(r'"?([0-9]+[a-z]+)"?\s*;\s*r=(\d+)\s*;\s*t=(\d+)', part)
        if m:
            out[m.group(1)] = (int(m.group(2)), int(m.group(3)))
    return out


class BufferClient:
    def __init__(self, api_key, *, session=None, rate_floor=10, max_wait=90, attempts=3, timeout=60,
                 api_url=config.API_URL, upload_url=config.UPLOAD_URL, sleep=time.sleep, log=None):
        if not api_key:
            raise BufferError('BUFFER_API_KEY is not configured', code='NO_KEY')
        self._s = session or requests.Session()
        self._s.headers['Authorization'] = f'Bearer {api_key}'
        self.api_url, self.upload_url = api_url, upload_url
        self.rate_floor, self.max_wait, self.attempts, self.timeout = rate_floor, max_wait, attempts, timeout
        self.rate = {}
        self.requests_made = 0
        self._sleep = sleep
        self._log = log or (lambda *a: None)

    def __repr__(self):  # never show the key
        return f'<BufferClient {self.api_url} requests={self.requests_made}>'

    # ------------------------------------------------------------------ transport
    def _track(self, resp):
        rl = parse_ratelimit(resp.headers.get('RateLimit', ''))
        if rl:
            self.rate.update(rl)

    def _guard(self):
        r = self.rate.get('15m')
        if r and r[0] <= self.rate_floor:
            raise RateLimited(f'15-minute quota almost used ({r[0]} left), pausing until reset in {r[1]} s',
                              retry_after=r[1], window='15m')
        for w in ('24h', '30d'):
            r = self.rate.get(w)
            if r and r[0] <= 2:
                raise RateLimited(f'{w} quota exhausted ({r[0]} left)', retry_after=r[1], window=w)

    def _wait_429(self, resp, attempt):
        try:
            ra = int(float(resp.headers.get('Retry-After', '60')))
        except ValueError:
            ra = 60
        window = None
        try:
            window = resp.json()['errors'][0]['extensions'].get('window')
        except Exception:
            pass
        if ra > self.max_wait or attempt >= self.attempts:
            raise RateLimited(f'Buffer rate limit ({window or "?"}), retry after {ra} s', retry_after=ra, window=window)
        self._log(f'Buffer: rate limited, waiting {ra} s')
        self._sleep(ra + random.uniform(0.5, 2.0))

    def graphql(self, query, variables=None, *, write=False):
        """Returns `data`. Raises BufferError/UncertainError/RateLimited."""
        body = {'query': query}
        if variables:
            body['variables'] = variables
        for attempt in range(1, self.attempts + 1):
            self._guard()
            try:
                self.requests_made += 1
                resp = self._s.post(self.api_url, json=body, timeout=self.timeout)
            except requests.RequestException as ex:
                kind = type(ex).__name__
                if write:
                    raise UncertainError(f'network error during write ({kind})', code='NETWORK') from None
                if attempt >= self.attempts:
                    raise BufferError(f'network error ({kind})', code='NETWORK', retryable=True) from None
                self._sleep(2 ** attempt + random.random())
                continue
            self._track(resp)
            if resp.status_code == 429:
                self._wait_429(resp, attempt)
                continue
            if resp.status_code >= 500:
                if write:
                    raise UncertainError(f'HTTP {resp.status_code} during write', code='HTTP_5XX')
                if attempt >= self.attempts:
                    raise BufferError(f'HTTP {resp.status_code}', code='HTTP_5XX', retryable=True)
                self._sleep(2 ** attempt + random.random())
                continue
            if resp.status_code in (401, 403):
                raise BufferError(f'HTTP {resp.status_code}: API key missing, invalid or without permission',
                                  code='UNAUTHORIZED' if resp.status_code == 401 else 'FORBIDDEN')
            try:
                payload = resp.json()
            except ValueError:
                if write:
                    raise UncertainError(f'unreadable response (HTTP {resp.status_code}) during write', code='BAD_RESPONSE')
                raise BufferError(f'unreadable response (HTTP {resp.status_code})', code='BAD_RESPONSE')
            errs = payload.get('errors') or []
            if errs:
                codes = [((e.get('extensions') or {}).get('code') or 'GRAPHQL') for e in errs]
                msg = '; '.join(str(e.get('message', ''))[:200] for e in errs)
                if 'RATE_LIMIT_EXCEEDED' in codes:
                    self._wait_429(resp, attempt)
                    continue
                if 'UNEXPECTED' in codes:
                    if write:
                        raise UncertainError(f'UNEXPECTED during write: {msg}', code='UNEXPECTED')
                    if attempt < self.attempts:
                        self._sleep(2 ** attempt + random.random())
                        continue
                raise BufferError(msg or 'GraphQL error', code=codes[0], details={'codes': codes})
            return payload.get('data') or {}
        raise BufferError('retries exhausted', code='RETRIES')

    # ------------------------------------------------------------------ discovery (read-only)
    def organizations(self):
        d = self.graphql('query GetOrganizations { account { organizations { id } } }')
        return ((d.get('account') or {}).get('organizations')) or []

    def channels(self, organization_id):
        q = ('query GetChannels { channels(input: {organizationId: %s}) '
             '{ id name displayName service isQueuePaused } }' % gql_literal(organization_id))
        return self.graphql(q).get('channels') or []

    def type_fields(self, type_name):
        """Introspection (read-only) – used by `check` to confirm the schema matches this code."""
        q = ('query T { __type(name: %s) { name kind fields { name } inputFields { name } enumValues { name } } }'
             % gql_literal(type_name))
        return self.graphql(q).get('__type')

    def posts(self, organization_id, *, statuses=('scheduled',), channel_ids=None, first=50, max_pages=5):
        out, after = [], None
        for _ in range(max_pages):
            flt = {'status': [Enum(s) for s in statuses]}
            if channel_ids:
                flt['channelIds'] = list(channel_ids)
            args = f'first: {int(first)}'
            if after:
                args += f', after: {gql_literal(after)}'
            q = ('query GetPosts { posts(%s, input: {organizationId: %s, filter: %s, '
                 'sort: [{field: dueAt, direction: asc}]}) { edges { node { id text dueAt channelId } } '
                 'pageInfo { hasNextPage endCursor } } }' % (args, gql_literal(organization_id), gql_literal(flt)))
            d = self.graphql(q).get('posts') or {}
            out += [e['node'] for e in d.get('edges') or [] if e.get('node')]
            pi = d.get('pageInfo') or {}
            if not pi.get('hasNextPage') or not pi.get('endCursor'):
                break
            after = pi['endCursor']
        return out

    def assets(self, organization_id, ids):
        q = ('query GetAssets { assets(input: {organizationId: %s, ids: %s}) { edges { node { id status type } } } }'
             % (gql_literal(organization_id), gql_literal(list(ids))))
        d = self.graphql(q).get('assets') or {}
        return [e['node'] for e in d.get('edges') or [] if e.get('node')]

    # ------------------------------------------------------------------ uploads (tus 1.0.0)
    def upload_file(self, path, organization_id, *, chunk=50 * 1024 * 1024):
        path = Path(path)
        size = path.stat().st_size
        meta = 'filename {},organizationId {}'.format(
            base64.b64encode(path.name.encode()).decode(), base64.b64encode(organization_id.encode()).decode())
        base = {'Tus-Resumable': '1.0.0', 'Content-Type': 'application/offset+octet-stream'}
        for attempt in range(1, self.attempts + 1):
            try:
                with open(path, 'rb') as fh:
                    first = fh.read(chunk)
                    hdr = dict(base, **{'Upload-Length': str(size), 'Upload-Metadata': meta})
                    self.requests_made += 1
                    resp = self._s.post(self.upload_url, data=first, headers=hdr, timeout=max(self.timeout, 300))
                    self._track(resp)
                    if resp.status_code == 429:
                        self._wait_429(resp, attempt)
                        continue
                    self._raise_upload(resp)
                    asset = self._asset_from(resp)
                    offset = len(first)
                    loc = resp.headers.get('Location')
                    while asset is None and offset < size:
                        if not loc:
                            raise BufferError('upload: no Location header for remaining parts', code='UPLOAD')
                        url = requests.compat.urljoin(self.upload_url, loc)
                        part = fh.read(chunk)
                        hdr = dict(base, **{'Upload-Offset': str(offset)})
                        self.requests_made += 1
                        resp = self._s.patch(url, data=part, headers=hdr, timeout=max(self.timeout, 300))
                        self._track(resp)
                        self._raise_upload(resp)
                        offset += len(part)
                        asset = self._asset_from(resp)
                    if asset is None:
                        raise BufferError('upload finished without an asset in the response', code='UPLOAD')
                    return asset
            except (requests.RequestException, UncertainError) as ex:
                if attempt >= self.attempts:
                    raise BufferError(f'upload failed ({type(ex).__name__})', code='UPLOAD', retryable=True) from None
                self._sleep(2 ** attempt + random.random())
        raise BufferError('upload retries exhausted', code='UPLOAD')

    @staticmethod
    def _asset_from(resp):
        if resp.status_code not in (200, 201):
            return None
        try:
            j = resp.json()
        except ValueError:
            return None
        if isinstance(j, dict) and j.get('id'):
            return j
        if isinstance(j, dict) and isinstance(j.get('asset'), dict) and j['asset'].get('id'):
            return j['asset']
        return None

    @staticmethod
    def _raise_upload(resp):
        sc = resp.status_code
        if sc in (200, 201, 204):
            return
        reason = {400: 'invalid request', 401: 'invalid or expired API key', 403: 'missing assets:write scope or no access',
                  413: 'file too large', 415: 'unsupported format', 422: 'file unreadable'}.get(sc, '')
        if sc >= 500:
            raise UncertainError(f'upload HTTP {sc}', code='HTTP_5XX')
        raise BufferError(f'upload HTTP {sc} {reason}'.strip(), code=f'UPLOAD_{sc}')

    def wait_asset_ready(self, organization_id, asset_id, *, max_total=600):
        """Polls after 5 s, doubling, capped at 60 s between polls (per hosting-media guide)."""
        delay, waited = 5, 0
        while waited <= max_total:
            nodes = self.assets(organization_id, [asset_id])
            st = (nodes[0].get('status') if nodes else None) or 'unknown'
            if st == 'ready':
                return nodes[0]
            if st == 'failed':
                raise BufferError(f'asset {asset_id} processing failed', code='ASSET_FAILED')
            self._sleep(delay)
            waited += delay
            delay = min(delay * 2, 60)
        raise BufferError(f'asset {asset_id} not ready after {max_total} s', code='ASSET_TIMEOUT', retryable=True)

    POST_FIELDS = ('id status text dueAt sentAt createdAt schedulingType shareMode isCustomScheduled notificationStatus '
                   'externalLink via channelId channelService error { message rawError supportUrl } '
                   'assets { id type status mimeType source thumbnail ... on VideoAsset { video { durationMs width height '
                   'audioCodec videoCodec frameRate fileSize containerFormat isVideoProcessing isTranscodingRequired } } } '
                   'metadata { ... on TiktokPostMetadata { title isAiGenerated isBrandedContent isBrandOrganic type } }')

    def get_post(self, post_id):
        q = 'query GetPost { post(input: {id: %s}) { %s } }' % (gql_literal(post_id), self.POST_FIELDS)
        return self.graphql(q).get('post')

    def channel(self, channel_id):
        q = ('query GetChannel { channel(input: {id: %s}) { id name service type isDisconnected isLocked '
             'isQueuePaused hasActiveMemberDevice scopes timezone allowedActions } }' % gql_literal(channel_id))
        return self.graphql(q).get('channel')

    def daily_limits(self, channel_id):
        q = ('query L { dailyPostingLimits(input: {channelIds: [%s]}) { channelId isAtLimit limit scheduled sent } }'
             % gql_literal(channel_id))
        return self.graphql(q).get('dailyPostingLimits') or []

    # ------------------------------------------------------------------ writes
    def edit_post(self, post_input):
        q = ('mutation EditPost { editPost(input: %s) { '
             '... on PostActionSuccess { post { id status dueAt schedulingType shareMode } } '
             '... on MutationError { message } } }' % gql_literal(post_input))
        res = self.graphql(q, write=True).get('editPost')
        if not res:
            raise UncertainError('editPost returned no result', code='EMPTY')
        if res.get('post'):
            return res['post']
        raise MutationFailed(res.get('message') or 'editPost rejected', code='MUTATION_ERROR')

    def create_post(self, post_input):
        q = ('mutation CreatePost { createPost(input: %s) { '
             '... on PostActionSuccess { post { id dueAt schedulingType } } '
             '... on MutationError { message } } }' % gql_literal(post_input))
        res = self.graphql(q, write=True).get('createPost')
        if not res:
            raise UncertainError('createPost returned no result', code='EMPTY')
        if res.get('post'):
            return res['post']
        raise MutationFailed(res.get('message') or 'createPost rejected', code='MUTATION_ERROR')

    def delete_post(self, post_id):
        q = ('mutation DeletePost { deletePost(input: {id: %s}) { '
             '... on DeletePostSuccess { __typename } ... on MutationError { message } } }' % gql_literal(post_id))
        res = self.graphql(q, write=True).get('deletePost') or {}
        if res.get('message'):
            raise MutationFailed(res['message'], code='MUTATION_ERROR')
        return True
