"""Compare my sorting of a level's collapses with someone else's: python3 sorting.py 3. Run from the repo root."""
import itertools, json, sys
here = f"level{sys.argv[1]}"
jsonl = lambda f: [json.loads(line) for line in open(f) if line.strip()]
K = [tuple(x) for x in json.load(open(f"{here}/sort_key.json"))]
L, P = jsonl(f"{here}/L_sort.jsonl"), jsonl(f"{here}/problems.jsonl")
q = {p["id"]: p["q"] for p in P}
mine = {tuple(x): p["id"] for p in P for x in p["from"]}
theirs = {K[i - 1]: n for n, g in enumerate(L) for i in g["items"]}
assert mine.keys() == theirs.keys()
pairs = list(itertools.combinations(mine, 2))
a, b = ({p for p in pairs if g[p[0]] == g[p[1]]} for g in (mine, theirs))
print(f"{here}: mine {len(P)}, theirs {len(L)}; pairings mine {len(a)}, theirs {len(b)}, shared {len(a & b)} of {len(a | b)}")
print("\nThey split:")
for p in P:
    s = {theirs[tuple(x)] for x in p["from"]}
    if len(s) > 1:
        print(p["id"], p["q"], "=>", [L[n]["q"] for n in s])
joined = set()
print("\nThey join:")
for g in L:
    s = sorted({mine[K[i - 1]] for i in g["items"]})
    joined |= set(itertools.combinations(s, 2))
    if len(s) > 1:
        print(g["q"], "<=", [(n, q[n]) for n in s])
print("\njoined pairs:", sorted(joined))
