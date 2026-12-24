"""Every judged link that has a new problem in it, with both judges' verdicts -> round2/links.jsonl. Run from the repo root."""
import json, os, re, sys
sys.path.insert(0, "round2")
from sample import P
jl = lambda f: [json.loads(line) for line in open(f) if line.strip()]
exec(next(line for line in open("map/build.py") if line.startswith("SHORT = ")))  # the labels of the first 64
SHORT |= {p["id"]: p["short"] for p in jl("round2/new.jsonl")}
text = {}
for w in "12":
    for r in jl(f"round2/F{w}_find2.jsonl"):
        a, b = sorted((r["a"], r["b"]))
        name = lambda m: f"“{SHORT[int(m[1])]}”" if int(m[1]) in (a, b) else m[0]
        text.setdefault((a, b), (r["one"], re.sub(r"\b(\d{1,3})\b(?! times| in \d)", name, r["part"])))
for line in open("round2/pairs.txt"):
    k, one, part = line.rstrip("\n").split(" | "); text[tuple(sorted(map(int, k.split())))] = (one, part)
said = {}
for line in open("round2/notes.txt"):  # judges' own finds, and anything reworded since
    if line.strip() and line[0] != "#":
        k, one, part = line.rstrip("\n").split(" | "); said[tuple(sorted(map(int, k.split())))] = (one, part)
out = {}
for name in ("sample", "links", "found"):
    if not os.path.exists(f"round2/K_{name}2.jsonl"):
        print("not judged yet:", name); continue
    got = [{r["n"]: r["one"] for r in jl(f"round2/{w}_{name}2.jsonl")} for w in "JK"]
    for n, (g, a, b) in enumerate(json.load(open(f"round2/{name}_key.json")), 1):
        if b > 64:
            v = [n in x for x in got]
            if (a, b) in out:  # read twice: once in the random list and once as a link
                out[a, b]["votes"] += v; continue
            if g in ("mine", "found") or any(v):
                out[a, b] = {"a": a, "b": b, "votes": v, "judge": next((x[n] for x in got if n in x), "")}
need = []
for (a, b), r in out.items():
    one, part = said.get((a, b)) or text.get((a, b)) or (r["judge"], "")
    r |= {"one": one, "part": part, "grade": 2 if all(r["votes"]) else 1 if any(r["votes"]) else 0}; del r["judge"]
    if r["grade"] and not part: need.append((a, b, P[a], P[b], one))
open("round2/links.jsonl", "w").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in sorted(out.values(), key=lambda r: (r["a"], r["b"]))))
print({g: sum(r["grade"] == g for r in out.values()) for g in (2, 1, 0)}, "still need a note:", len(need))
for x in need: print(*x, sep=" | ")
