"""Score a round's judging and write the leaps that stay. python3 leaps/score.py ROUND, from the repo root.
A leap stays if both judges find it interesting, unless one of them says that another leap shows the same thing better and that other leap stays."""
import json, sys
from collections import Counter
n = sys.argv[1]
jl = lambda f: [json.loads(line) for line in open(f) if line.strip()]
key = json.load(open(f"leaps/key{n}.json"))
J = {w: {r["n"]: r for r in jl(f"leaps/{w}_leaps{n}.jsonl")} for w in "JK"}
N = range(1, len(key) + 1)
assert all(set(J[w]) == set(N) for w in "JK")
size = Counter(g for g, _, _ in key)
for w in "JK":
    yes = Counter(key[i - 1][0] for i in N if J[w][i]["interesting"])
    print(w, sum(yes.values()), {g: f"{yes[g]}/{size[g]}" for g in sorted(size)}, "| repeats:", sum("same_as" in J[w][i] for i in N))
print("the judges agree on", sum(J["J"][i]["interesting"] == J["K"][i]["interesting"] for i in N), "of", len(key))
both = {i for i in N if all(J[w][i]["interesting"] for w in "JK")}
stay = set(both)
while True:
    out = {i for i in stay if any(J[w][i].get("same_as") in stay - {i} for w in "JK")}
    # if two point at each other, the lower number stays
    out = {i for i in out if not any(J[w][i].get("same_as") in out and i < J[w][i]["same_as"] and any(J[v][J[w][i]["same_as"]].get("same_as") == i for v in "JK") for w in "JK")}
    if not out: break
    stay -= out
print("both interesting:", len(both), dict(Counter(key[i - 1][0] for i in both)))
print("and not a repeat:", len(stay), dict(Counter(key[i - 1][0] for i in stay)))
src = {}
for g in size:
    f = "leaps/dull.jsonl" if g == "dull" else f"round2/{g[1]}_fell.jsonl" if g[0] == "0" else f"leaps/L{g}.jsonl"
    for r in jl(f): src[g, r["from"], r["other"]] = r
# facts I put right after the judging; the judges saw the walkers' wording
FIX = {"I get only about three cups, and I learn that the sugar finds room between the tiny bits of water.": "I get only about three cups, and I learn that a cup of dry sugar is partly air.",
       "The very first metre stick could not be wrong about a metre, but only because people had agreed to call the length of that stick a metre.": "For a long time one metal bar in Paris could not be wrong about a metre, but only because people had agreed to call the length of that bar a metre.",
       "Many different germs can give me the same runny nose, so doctors say that a cold is many illnesses with one name.": "Many different viruses can give me the same runny nose, and a test can tell them apart."}
with open("leaps/kept.jsonl", "w") as f:
    for i in sorted(stay, key=lambda i: (key[i - 1][1], i)):
        if key[i - 1][0] == "dull": continue
        r = src[tuple(key[i - 1])]
        f.write(json.dumps({k: r[k] for k in ("from", "other", "same", "until", "here")} | {"there": FIX.get(r["there"], r["there"])} | {"shows": r.get("shows") or J["J"][i]["shows"], "found": key[i - 1][0]}, ensure_ascii=False) + "\n")
