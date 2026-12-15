"""Daily publishing slots (default 12:00, 17:00, 21:00 Europe/Berlin) → UTC dueAt values for Buffer."""
import datetime as dt
from zoneinfo import ZoneInfo


def parse_iso(s):
    if not s:
        return None
    s = s.replace('Z', '+00:00')
    d = dt.datetime.fromisoformat(s)
    return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)


def to_buffer(d):
    """ISO 8601 UTC with milliseconds, as in the docs example: 2026-03-10T15:00:00.000Z"""
    return d.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')


def slot_times(day, slots, tz):
    z = ZoneInfo(tz)
    for s in slots:
        h, m = (int(x) for x in s.split(':'))
        # zoneinfo handles CET/CEST; non-existent/ambiguous wall times don't occur at 12/17/21 h
        yield dt.datetime(day.year, day.month, day.day, h, m, tzinfo=z).astimezone(dt.timezone.utc)


def next_free_slots(now, taken, count, *, slots=('12:00', '17:00', '21:00'), tz='Europe/Berlin',
                    lead_minutes=20, tolerance_minutes=10, horizon_days=60):
    """Return `count` free slot datetimes (UTC). A slot is taken if any existing post is due within
    ±tolerance_minutes of it (our own posts or posts created by hand in Buffer)."""
    now = now.astimezone(dt.timezone.utc)
    earliest = now + dt.timedelta(minutes=lead_minutes)
    taken = sorted(t.astimezone(dt.timezone.utc) for t in taken if t)
    tol = dt.timedelta(minutes=tolerance_minutes)
    out = []
    day = now.astimezone(ZoneInfo(tz)).date()
    for _ in range(horizon_days):
        for st in slot_times(day, slots, tz):
            if st < earliest:
                continue
            if any(abs(st - t) <= tol for t in taken):
                continue
            out.append(st)
            if len(out) >= count:
                return out
        day += dt.timedelta(days=1)
    return out
