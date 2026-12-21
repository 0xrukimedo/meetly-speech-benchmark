"""Score every output file against the reference texts. Python standard library only.

    python3 tools/score.py                    # needs data/refs.jsonl (make it with tools/refs.py)
    python3 tools/score.py --refs FILE

Writes results/scores.json (4 decimals) and results/scores.md (rounded once, from the unrounded rates)."""
import argparse, json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import counts, english_kept, norm, rows
from fair import wrong

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SETS = [("fleurs_hi", "Hindi, read speech (FLEURS)"), ("kathbath_hi", "Hindi, read speech (Kathbath)"),
        ("gramvaani_hi", "Hindi, phone-in radio (Gramvaani)"), ("fleurs_bn", "Bengali, read speech (FLEURS)"),
        ("fleurs_en", "English, read speech (FLEURS, 40 clips)"), ("hinglish", "Hindi-English mixed (MUCS 2021)")]
NAMES = {"meetly-v12": "Meetly v12", "meetly-v12-mixed": "Meetly v12, English in English letters",
         "open-f": "Open model F", "open-f-mixed": "Open model F, English in English letters", "open-c": "Open model C",
         "cloud-a": "Commercial cloud AI model A", "cloud-b": "Commercial cloud AI model B"}
# which sets each output file must cover in full
COVERS = {"meetly-v12": "all", "meetly-v12-mixed": "all", "open-f": "all", "open-c": "all",
          "open-f-mixed": ("fleurs_en", "hinglish"), "cloud-a": ("hinglish",), "cloud-b": ("hinglish",)}
# the comparison point in each set: v12 in the mode that matches how the reference is written
BASE = {"fleurs_en": "meetly-v12-mixed", "hinglish": "meetly-v12-mixed"}
ROUNDS, SEED = 10000, 7
MEASURES = {"wer": "word errors", "either": "either alphabet", "edges": "either alphabet, clip edges ignored"}


def rate(pairs):
    return 100.0 * sum(e for e, _ in pairs) / max(1, sum(n for _, n in pairs))


def load(a, clips):
    ref = {}
    for r in rows(a.refs):
        if r["id"] in ref:
            raise SystemExit("STOPPED: reference %s appears twice." % r["id"])
        ref[r["id"]] = r["ref"]
    ids = {c["id"]: c["set"] for c in clips}
    if len(ids) != len(clips):
        raise SystemExit("STOPPED: data/clips.jsonl lists a clip twice.")
    if set(ref) != set(ids):
        raise SystemExit("STOPPED: references and data/clips.jsonl differ (%d missing, %d extra). Run tools/refs.py."
                         % (len(set(ids) - set(ref)), len(set(ref) - set(ids))))
    hyp = {}
    for f in sorted(os.listdir(a.outputs)):
        if not f.endswith(".jsonl"):
            continue
        e, h = f[:-6], {}
        if e not in NAMES:
            raise SystemExit("STOPPED: unknown output file %s." % f)
        for r in rows(os.path.join(a.outputs, f)):
            if r["id"] in h or r["id"] not in ids:
                raise SystemExit("STOPPED: %s has a duplicate or unknown clip %s." % (f, r["id"]))
            h[r["id"]] = r["hyp"]
        want = {i for i, s in ids.items() if COVERS[e] == "all" or s in COVERS[e]}
        if set(h) != want:
            raise SystemExit("STOPPED: %s covers %d clips, expected %d." % (f, len(h), len(want)))
        hyp[e] = h
    if set(hyp) != set(COVERS):
        raise SystemExit("STOPPED: missing output files: %s" % sorted(set(COVERS) - set(hyp)))
    return ref, hyp


def draws(groups, rounds=ROUNDS, seed=SEED):
    """Bootstrap draws of whole groups of clips (clips that share a reference sentence are one group)."""
    rnd = random.Random(seed)
    k = len(groups)
    return [[i for g in rnd.choices(range(k), k=k) for i in groups[g]] for _ in range(rounds)]


def end(x):
    """A range end, with two decimals when one would show a misleading 0.0."""
    return "%+.2f" % x if 0 < abs(x) < 0.05 else "%+.1f" % x


def interval(values):
    values.sort()
    return values[int(0.025 * len(values))], values[int(0.975 * len(values)) - 1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--refs", default=os.path.join(ROOT, "data", "refs.jsonl"))
    ap.add_argument("--outputs", default=os.path.join(ROOT, "results", "outputs"))
    ap.add_argument("--write", default=os.path.join(ROOT, "results"))
    a = ap.parse_args()
    clips = rows(os.path.join(ROOT, "data", "clips.jsonl"))
    ref, hyp = load(a, clips)
    rep, md = {}, []
    for s, title in SETS:
        items = [c for c in clips if c["set"] == s]
        mins = sum(c["seconds"] for c in items) / 60
        by_ref = {}
        for i, c in enumerate(items):
            by_ref.setdefault(norm(ref[c["id"]]), []).append(i)
        D = draws(list(by_ref.values()))
        measures = ["wer", "either", "edges"] if s == "hinglish" else ["wer"]
        rep[s] = {"title": title, "clips": len(items), "distinct_sentences": len(by_ref), "minutes": round(mins, 1), "systems": {}}
        md += ["", "### %s: %d clips (%d distinct sentences), %.0f min" % (title, len(items), len(by_ref), mins), ""]
        head = "| System | Word errors | 95% range | Letter errors |"
        if s == "hinglish":
            head += " Either alphabet | Either alphabet, clip edges ignored | English reference words written in English letters |"
        md += [head, "|" + "---|" * (head.count("|") - 1)]
        per = {}
        for e in NAMES:
            if e not in hyp or not all(c["id"] in hyp[e] for c in items):
                continue
            h = [hyp[e][c["id"]] for c in items]
            r = [ref[c["id"]] for c in items]
            full = [counts(x, y) for x, y in zip(h, r)]
            per[e] = {"wer": [(f[0], f[1]) for f in full]}
            cer = rate([(f[2], f[3]) for f in full])
            d = {"name": NAMES[e], "wer": rate(per[e]["wer"]), "cer": cer}
            d["wer_range"] = list(interval([rate([per[e]["wer"][i] for i in ix]) for ix in D]))
            line = "| %s | %.1f%% | %.1f-%.1f | %.1f%% |" % (NAMES[e], d["wer"], *d["wer_range"], cer)
            if s == "hinglish":
                per[e]["either"] = [wrong(x, y) for x, y in zip(h, r)]
                per[e]["edges"] = [wrong(x, y, ends_free=True) for x, y in zip(h, r)]
                k = [english_kept(x, y) for x, y in zip(h, r)]
                d["either"], d["edges"] = rate(per[e]["either"]), rate(per[e]["edges"])
                d["edges_range"] = list(interval([rate([per[e]["edges"][i] for i in ix]) for ix in D]))
                d["english_in_english_letters"] = [sum(x[0] for x in k), sum(x[1] for x in k)]
                line += " %.1f%% | %.1f%% (%.1f-%.1f) | %d of %d |" % (d["either"], d["edges"], *d["edges_range"], *d["english_in_english_letters"])
            rep[s]["systems"][e] = d
            md.append(line)
        base = BASE.get(s, "meetly-v12")
        md += ["", "Paired 95%% ranges on the same draws, other system minus %s, in points. Below zero: the other system made fewer errors. "
               "A range that includes zero means no clear difference was found, not that the two are equal." % NAMES[base], ""]
        for e in NAMES:
            if e == base or e not in per:
                continue
            parts = []
            for m in measures:
                p, b = per[e][m], per[base][m]
                lo, hi = interval([rate([p[i] for i in ix]) - rate([b[i] for i in ix]) for ix in D])
                say = "%s fewer errors" % NAMES[e] if hi < 0 else "%s fewer errors" % NAMES[base] if lo > 0 else "no clear difference"
                rep[s]["systems"][e]["minus_%s_%s" % (base, m)] = [lo, hi, say]
                parts.append("%s %s to %s (%s)" % (MEASURES[m], end(lo), end(hi), say))
            md.append("- %s: %s" % (NAMES[e], "; ".join(parts)))

    def r4(x):
        return round(x, 4) if isinstance(x, float) else [r4(v) for v in x] if isinstance(x, list) else {k: r4(v) for k, v in x.items()} if isinstance(x, dict) else x
    os.makedirs(a.write, exist_ok=True)
    with open(os.path.join(a.write, "scores.json"), "w", encoding="utf-8") as f:
        json.dump(r4(rep), f, indent=1, ensure_ascii=False)
    with open(os.path.join(a.write, "scores.md"), "w", encoding="utf-8") as f:
        f.write("# Scores\n\nWritten by `python3 tools/score.py`. Lower is better. 95%% ranges: %d bootstrap draws (seed %d) of whole groups of clips, "
                "where clips that share a reference sentence form one group. Ranges are not adjusted for the number of comparisons.\n"
                % (ROUNDS, SEED) + "\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
