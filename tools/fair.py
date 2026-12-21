"""Two extra, exploratory word counts for mixed Hindi-English speech. Python standard library only.

1. Either alphabet (approximate): an English word may be written in English letters or in Hindi letters
   (meeting / मीटिंग). Both count as the same word when their consonant signatures are identical and not empty.
   Vowels are ignored, so this is approximate.
2. Clip edges ignored (best-substring): the Hindi-English test clips are cut wider than their reference text,
   so words written before the first reference word or after the last one cost nothing. This forgives extra
   words at the edges whether they were really said or not."""
import re
from common import norm

LATIN = re.compile(r"[a-z][a-z']*$")
INDIAN = re.compile("[\u0900-\u09ff]+")          # Devanagari and Bengali letters and signs
# the same consonants sit at the same place in every Indian script block, so one table serves Hindi and Bengali
CONS = dict(zip(range(0x15, 0x3A), "KKGGNJJJJNTTDDNTTDDNNPPBBMJRRLLLBSSSH"))
CONS.update({0x02: "N", 0x01: "N"})
EXTRA = {0x58: "K", 0x59: "K", 0x5A: "G", 0x5B: "J", 0x5C: "R", 0x5D: "R", 0x5E: "P", 0x5F: "J", 0x70: "R", 0x71: "B"}


def latin(w):
    return bool(LATIN.match(w))


def sound(w):
    """A word's consonants, roughly, whatever script it is in: मीटिंग and meeting both give MTNG."""
    if latin(w):
        w = re.sub(r"tion|sion", "SN", w)
        for a, b in (("tch", "J"), ("sch", "S"), ("ph", "P"), ("sh", "S"), ("ch", "J"), ("th", "T"), ("ck", "K"), ("gh", "G"), ("qu", "KB"), ("x", "KS")):
            w = w.replace(a, b)
        w = re.sub(r"c(?=[eiy])", "S", w)
        t = "".join(c if c.isupper() else {"k": "K", "c": "K", "q": "K", "g": "G", "j": "J", "z": "J", "t": "T", "d": "D", "n": "N", "m": "M", "p": "P", "f": "P",
                                           "b": "B", "v": "B", "w": "B", "r": "R", "l": "L", "s": "S"}.get(c, "") for c in w)
    else:
        t = ""
        for c in w:
            o = ord(c) - (0x0980 if 0x0980 <= ord(c) < 0x0A00 else 0x0900)
            t += CONS.get(o) or EXTRA.get(o, "")
        t = t.replace("H", "")
    return re.sub(r"(.)\1+", r"\1", t)


def same(a, b):
    """Same word? Exact match, or one English-letter word and one Hindi- or Bengali-letter word whose consonant
    signatures are identical and not empty. Vowels are ignored, so this is approximate."""
    if a == b:
        return True
    if latin(a) == latin(b):
        return False
    english, other = (a, b) if latin(a) else (b, a)
    if not INDIAN.fullmatch(other):
        return False
    x, y = (sound(w).replace("SN", "GN").replace("J", "G") for w in (english, other))
    return bool(x) and x == y


def wrong(hyp, ref, ends_free=False):
    """(words wrong, reference words), any alphabet. ends_free: words heard before or after the reference cost nothing."""
    h, r = norm(hyp).split(), norm(ref).split()
    prev = list(range(len(r) + 1))
    best = prev[-1]
    for i, x in enumerate(h, 1):
        cur = [0 if ends_free else i]
        for j, y in enumerate(r, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (not same(x, y))))
        prev = cur
        best = min(best, prev[-1])
    return (best if ends_free else prev[-1]), len(r)
