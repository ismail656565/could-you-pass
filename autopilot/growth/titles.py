"""Longform-Titel-Generator (Growth Update V1).

Regeln (Besitzer 07.12.): ≤ 60 Zeichen, beginnt mit einem echten Suchbegriff, ehrlich zum Inhalt,
klare Herausforderung, keine erfundenen Statistiken („Only 1% …“), nicht jedes Video gleicher Aufbau.

    from growth import titles
    titles.generate(keyword='guess the flag', rounds=50, levels=('Easy', 'Impossible'), mechanic='classic', used=[...])
"""
import re

# Suchbegriffe mit belegtem Volumen (vidIQ 07.12.): flags quiz 99k, guess the flag quiz 89k, country flag quiz 65k, flag quiz hard 18k
KEYWORDS = {
    'guess the flag': 'Guess the Flag',
    'guess the flag quiz': 'Guess the Flag Quiz',
    'flag quiz hard': 'Flag Quiz Hard',
    'country flag quiz': 'Country Flag Quiz',
    'flags quiz': 'Flags Quiz',
    'flag quiz': 'Flag Quiz',
}

MECHANIC_PHRASE = {
    'classic': None,
    'missing': 'Spot the Missing Symbol',
    'wrongcolor': 'Which Color Is Wrong?',
    'zoom': 'Zoomed In',
    'real': 'Real or Fake?',
    'speed': '3 Seconds Each',
}

# Vorlagen: {kw} Suchbegriff, {n} Runden, {a}/{b} Schwierigkeit, {m} Mechanik, {s} Ziel-Score
TEMPLATES = [
    '{kw} – {n} Rounds, {a} to {b}',
    '{kw} – Can You Score {s}/{n}?',
    '{kw} – Can You Beat All {n} Rounds?',
    '{kw} – {n} Flags, {a} to {b}',
    '{kw}: {m} – {n} Rounds',
    '{kw}: {m} – Can You Get {s}/{n}?',
    '{kw} ({a} to {b}) – {n} Rounds',
]

BANNED = re.compile(r'(\d+\s*%|only\s+\d|1 in \d+|nobody|no one can|99)', re.I)


def score_target(n):
    return int(round(n * 0.8))


def validate(title, keyword, existing=()):
    errs = []
    if len(title) > 60:
        errs.append(f'{len(title)} Zeichen > 60')
    if not title.lower().startswith(KEYWORDS.get(keyword, keyword).lower()):
        errs.append('beginnt nicht mit dem Suchbegriff')
    if BANNED.search(title):
        errs.append('unbelegte Statistik/Behauptung')
    if title in existing:
        errs.append('Titel schon verwendet')
    return errs


def template_of(title):
    for i, t in enumerate(TEMPLATES):
        pat = re.escape(t)
        for k in ('kw', 'n', 'a', 'b', 'm', 's'):
            pat = pat.replace(re.escape('{' + k + '}'), '.+?')
        if re.fullmatch(pat, title):
            return i
    return None


def generate(keyword, rounds, levels=('Easy', 'Impossible'), mechanic='classic', used=(), existing=()):
    """liefert gültige Titel, sortiert: zuletzt benutzte Vorlagen hinten (Abwechslung)"""
    kw = KEYWORDS.get(keyword, keyword.title())
    m = MECHANIC_PHRASE.get(mechanic)
    recent = [template_of(t) for t in list(used)[-3:]]
    out = []
    for i, t in enumerate(TEMPLATES):
        if '{m}' in t and not m:
            continue
        if mechanic != 'classic' and '{m}' not in t and mechanic in ('missing', 'wrongcolor', 'real'):
            continue  # Spezial-Mechanik muss im Titel stehen (Ehrlichkeit)
        title = t.format(kw=kw, n=rounds, a=levels[0], b=levels[1], m=m or '', s=score_target(rounds))
        if not validate(title, keyword, existing):
            out.append((i in recent, i, title))
    out.sort()
    return [t for _, _, t in out]


if __name__ == '__main__':
    for kw, n, mech in [('guess the flag', 50, 'classic'), ('flag quiz hard', 50, 'classic'), ('guess the flag quiz', 100, 'classic'),
                        ('country flag quiz', 100, 'classic'), ('flags quiz', 50, 'classic'), ('guess the flag quiz', 50, 'missing')]:
        print(kw, n, mech, '→', generate(kw, n, ('Easy', 'Legend' if 'country' in kw else 'Impossible'), mech)[:3])
