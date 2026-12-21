# /// script
# requires-python = ">=3.10"
# dependencies = ["pyarrow>=17"]
# ///
"""Fetch the reference texts of every test clip from the public datasets, at fixed versions, into data/refs.jsonl.

    uv run tools/refs.py            # shows what it would download, downloads nothing
    uv run tools/refs.py --go       # about 1.37 GB, kept in data/downloads/

Each file is fetched at a full commit id and checked against its size and full SHA-256 before use.
Only the text column is read; the audio is not decoded."""
import hashlib, json, os, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DL = os.path.join(ROOT, "data", "downloads")
HF = "https://huggingface.co/datasets/%s/resolve/%s/%s"


def rows(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def fetch(src):
    url = HF % (src["dataset"], src["revision"], src["file"])
    dest = os.path.join(DL, (src["dataset"] + "__" + src["revision"][:12] + "__" + src["file"]).replace("/", "__"))
    if not os.path.exists(dest):
        os.makedirs(DL, exist_ok=True)
        req = urllib.request.Request(url, headers={"User-Agent": "speech-benchmark/1.0"})
        with urllib.request.urlopen(req, timeout=60) as r, open(dest + ".part", "wb") as f:
            while True:
                b = r.read(1 << 20)
                if not b:
                    break
                f.write(b)
        os.replace(dest + ".part", dest)
    h = hashlib.sha256()
    with open(dest, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    size = os.path.getsize(dest)
    if size != src["bytes"] or h.hexdigest() != src["sha256"]:
        raise SystemExit("STOPPED: %s is not the file that was checked (%d bytes, sha256 %s). Delete it and try again." % (url, size, h.hexdigest()))
    return dest


def main():
    clips = rows(os.path.join(ROOT, "data", "clips.jsonl"))
    files = {}
    for c in clips:
        s = c["source"]
        files.setdefault((s["dataset"], s["revision"], s["file"]), s)
    if "--go" not in sys.argv:
        for (d, r, f), s in files.items():
            print("%8.1f MB  %s" % (s["bytes"] / 1e6, HF % (d, r, f)))
        print("%8.1f MB  in all. Nothing downloaded. Add --go to fetch." % (sum(s["bytes"] for s in files.values()) / 1e6))
        return
    text = {}
    for key, s in files.items():
        path = fetch(s)
        if path.endswith(".parquet"):
            import pyarrow.parquet as pq
            text[key] = pq.read_table(path, columns=[s["column"]]).column(s["column"]).to_pylist()
        else:                       # FLEURS: tab-separated; column 2 is the audio file name, column 3 the raw transcription
            text[key] = {}
            with open(path, encoding="utf-8") as f:
                for line in f:
                    p = line.rstrip("\n").split("\t")
                    if len(p) < s["column"]:
                        continue
                    if p[1] in text[key] and text[key][p[1]] != p[s["column"] - 1]:
                        raise SystemExit("STOPPED: %s lists %s twice with different texts." % (s["file"], p[1]))
                    text[key][p[1]] = p[s["column"] - 1]
    out, seen = [], set()
    for c in clips:
        if c["id"] in seen:
            raise SystemExit("STOPPED: clip %s is listed twice." % c["id"])
        seen.add(c["id"])
        s = c["source"]
        t = text[(s["dataset"], s["revision"], s["file"])]
        ref = t[s["row"]] if "row" in s else t.get(s["audio"])
        if not (ref or "").strip():
            raise SystemExit("STOPPED: no reference text for clip %s." % c["id"])
        out.append({"id": c["id"], "ref": ref})
    path = os.path.join(ROOT, "data", "refs.jsonl")
    with open(path, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("%d reference texts written to %s" % (len(out), path))


if __name__ == "__main__":
    main()
