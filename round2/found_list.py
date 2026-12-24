"""Shuffle what the two finders found and no judge has read yet with random pairs. Run once, from the repo root."""
import json, random
from sample import P, pool
jl = lambda f: [json.loads(line) for line in open(f) if line.strip()]
seen = {tuple(k[1:]) for f in ("sample_key", "links_key") for k in json.load(open(f"round2/{f}.json"))}
found = {}
for w in "12":
    for r in jl(f"round2/F{w}_find2.jsonl"):
        p = tuple(sorted((r["a"], r["b"])))
        assert p[0] != p[1] and p[1] > 64, p
        found.setdefault(p, []).append(w)
mine = {tuple(sorted(map(int, l.split(" | ")[0].split()))) for l in open("round2/pairs.txt") if l.strip()}
new = [p for p in found if p not in seen]
print(len(found), "found,", len(set(found) & mine), "of them mine too,", len(mine - set(found)), "of mine not found,", len(new), "not judged yet,", sum(len(v) == 2 for v in found.values()), "by both finders")
rnd = random.Random(91)
out = [("found", *p) for p in new] + [("random", *p) for p in rnd.sample([x for g in pool for x in pool[g] if x not in seen and x not in found], 120)]
rnd.shuffle(out); json.dump(out, open("round2/found_key.json", "w"))
flip = [(b, a) if rnd.random() < .5 else (a, b) for _, a, b in out]
open("/tmp/claude-0/s/327543968344/scratchpad/blind/found2.txt", "w").write("".join(f"{n}. {P[a]} /// {P[b]}\n" for n, (a, b) in enumerate(flip, 1)))
print(len(out))
