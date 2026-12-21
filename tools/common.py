"""Text clean-up and error counts. Python standard library only."""
import json, re, unicodedata

# letters AND vowel signs of the Indian scripts (Python's \w drops the vowel signs)
INDIC = "ऀ-ॣ०-९ॱ-෿"
# Devanagari, Bengali and Tamil digits -> 0-9
DIGITS = {ord(c): str(i % 10) for base in (0x0966, 0x09E6, 0x0BE6) for i, c in enumerate(map(chr, range(base, base + 10)))}


def norm(s):
    """Same words -> same text: Unicode NFC, no zero-width joiners, Indian digits as 0-9, no punctuation
    (the Indian full stop, the danda, included), lower case, single spaces."""
    s = unicodedata.normalize("NFC", str(s or "")).replace("‌", "").replace("‍", "").translate(DIGITS)
    s = re.sub("[।॥॰]", " ", s)
    s = re.sub(r"[^\w\s'" + INDIC + "]", " ", s).replace("_", " ")
    s = re.sub(r"(?<!\w)'|'(?!\w)", " ", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def edit(a, b):
    """Levenshtein distance between two sequences."""
    if len(a) < len(b):
        a, b = b, a
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


def counts(hyp, ref):
    """(word errors, reference words, letter errors, reference letters)"""
    h, r = norm(hyp), norm(ref)
    return edit(h.split(), r.split()), len(r.split()), edit(h, r), len(r)


def english_kept(hyp, ref):
    """(English words of the reference that came back in English letters, how many there were)"""
    want = re.findall(r"(?<![^\s])[a-z][a-z']*(?![^\s])", norm(ref))
    have = {}
    for w in norm(hyp).split():
        have[w] = have.get(w, 0) + 1
    ok = 0
    for w in want:
        if have.get(w):
            have[w] -= 1
            ok += 1
    return ok, len(want)


def rows(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]
