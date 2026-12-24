"""Score the second round's judges against what was written beforehand. Run from the repo root."""
import json, os, random
from sample import P, M, pool
jl = lambda f: [json.loads(line) for line in open(f) if line.strip()]
key = [tuple(k) for k in json.load(open("round2/sample_key.json"))]
got = {w: {r["n"]: r["one"] for r in jl(f"round2/{w}_sample2.jsonl")} for w in "JK"}
BELIEVE = {44, 48, 88, 112, 140, 142, 144, 151}  # about what to believe, not about what matters
rnd = random.Random(0)

def ratio(yes, rows):
    n = [sum(c for c, _ in rows), sum(not c for c, _ in rows)]
    y = [sum(c and k for c, k in rows), sum(k and not c for c, k in rows)]
    return y, n, (y[1] / n[1]) / (y[0] / n[0]) if y[0] else float("inf")

for name, side in (("all the questions", M), ("without what to believe", M - BELIEVE)):
    print("TEST 1,", name)
    for w in "JK":
        rows = [((a in side) != (b in side), n in got[w]) for n, (g, a, b) in enumerate(key, 1)
                if g in ("cross", "in") and not (side != M and {a, b} & BELIEVE)]
        y, n, r = ratio(got[w], rows)
        boot = sorted(ratio(None, rnd.choices(rows, k=len(rows)))[2] for _ in range(4000))
        print(f"  {w}: crossings {y[0]}/{n[0]} = {y[0]/n[0]:.1%}, same side {y[1]}/{n[1]} = {y[1]/n[1]:.1%}, ratio {r:.1f} (95% {boot[100]:.1f} to {boot[3900]:.1f})")
print("TEST 3, old pairs kept, by how many of the first judges accepted them")
for g in ("old2", "old1", "old0"):
    idx = [n for n, k in enumerate(key, 1) if k[0] == g]
    print(f"  {g}:", {w: sum(n in got[w] for n in idx) for w in "JK"}, "both", sum(n in got["J"] and n in got["K"] for n in idx), "of", len(idx))
print("  lost by both:", [key[n - 1][1:] for n, k in enumerate(key, 1) if k[0] == "old2" and n not in got["J"] and n not in got["K"]])
print("RANDOM PAIRS ACCEPTED (missed by me unless in pairs.txt)")
mine = {tuple(sorted(map(int, l.split(" | ")[0].split()))) for l in open("round2/pairs.txt") if l.strip()}
for n, (g, a, b) in enumerate(key, 1):
    w = [x for x in "JK" if n in got[x]]
    if g in ("cross", "in") and w:
        print(f"  {a}-{b} {g} {''.join(w)}{' mine' if (a, b) in mine else ''}: {P[a][:60]} / {P[b][:60]} -> {got[w[0]][n]}")
if os.path.exists("round2/J_links2.jsonl") and os.path.exists("round2/K_links2.jsonl"):
    lk = [tuple(k) for k in json.load(open("round2/links_key.json"))]
    G = {w: {r["n"]: r["one"] for r in jl(f"round2/{w}_links2.jsonl")} for w in "JK"}
    for g in ("mine", "random"):
        idx = [n for n, k in enumerate(lk, 1) if k[0] == g]
        c = [sum(n in G[w] for w in "JK") for n in idx]
        print("LINKS", g, "both", c.count(2), "one", c.count(1), "neither", c.count(0), {w: sum(n in G[w] for n in idx) for w in "JK"})
    both = [k[1:] for n, k in enumerate(lk, 1) if n in G["J"] and n in G["K"]]
    print("crossings both accept:", sum((a in M) != (b in M) for a, b in both), "of", len(both))
