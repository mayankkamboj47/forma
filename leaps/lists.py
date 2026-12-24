"""One shuffled list of leaps for the interest judges. python3 leaps/lists.py ROUND, from the repo root."""
import json, random, sys
sys.path.insert(0, "round2")
from sample import P
jl = lambda f: [json.loads(line) for line in open(f) if line.strip()]
n = int(sys.argv[1]); rnd = random.Random(100 + n)
rows = [("dull", r) for r in jl("leaps/dull.jsonl")]
if n == 1:
    rows += [(f"0{w}", r) for w in "AB" for r in jl(f"round2/{w}_fell.jsonl")]
rows += [(f"{n}{w}", r) for w in "ab" for r in jl(f"leaps/L{n}{w}.jsonl")]
rnd.shuffle(rows)
json.dump([[g, r["from"], r["other"]] for g, r in rows], open(f"leaps/key{n}.json", "w"), ensure_ascii=False)
when = lambda s: s if s.startswith("when") else "when " + s
with open(f"/tmp/claude-0/s/327543968344/scratchpad/blind/leaps_judge{n}.txt", "w") as f:
    for i, (g, r) in enumerate(rows, 1):
        f.write(f"{i}.\n  Question: {P[r['from']]}\n  Leap to: {r['other']}\n  The same question so far: {r['same']}\n  They part {when(r['until'])}\n  At that spot, the question: {r['here']}\n  At that spot, the leap: {r['there']}\n")
print(len(rows), {g: sum(x == g for x, _ in rows) for g in {x for x, _ in rows}})
