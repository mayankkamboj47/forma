"""Grade the level 2 links and write level2/README.md's data pages. Run from the repo root."""
import collections, itertools, json, os, sys
import networkx as nx

jsonl = lambda f: [json.loads(line) for line in open(f) if line.strip()]
rows = lambda f: [[x.strip() for x in line.split("|")] for line in open(f) if line.strip() and not line.startswith("#")]
ids = lambda s: tuple(int(n) for n in s.split())
P = {p["id"]: p for p in jsonl("level2/problems.jsonl")}
mine = {ids(r[0]): (r[1], r[2]) for r in rows("level2/pairs.txt")}
failed = {ids(r[0]): r[1] for r in rows("level2/failures.txt")}
key = json.load(open("level2/judge_key.json"))
parents = {n: {x for pair in p["from"] for x in pair} for n, p in P.items()}
VALUE = {38, 39, 40, 41, 42, 43}

judged, cal, again = {}, {}, {}
for w in "JK":
    judged[w], cal[w], again[w] = {}, {}, {}
    for r in jsonl(f"level2/{w}.jsonl"):
        kind, a, b = key[r["n"] - 1]
        {"new": judged, "cal": cal, "rep": again}[kind][w][a, b] = r

kinds = collections.Counter(k for k, _, _ in key)
print({w: len(judged[w]) for w in "JK"}, "of", kinds["new"], "| both", len(judged["J"].keys() & judged["K"].keys()))
for w in "JK":
    reps = [(a, b) for k, a, b in key if k == "rep"]
    print(w, "agrees with itself on", sum((p in again[w]) == (p in judged[w]) for p in reps), "of", len(reps), "repeats; accepted first/second time", sum(p in judged[w] for p in reps), sum(p in again[w] for p in reps))
    print(w, "marked same:", [p for p, r in judged[w].items() if r.get("same")])

# the same bar as at level 1? pairs whose grade there is known
grade1 = {}
exec(open("level2/grades1.py").read())
for w in "JK":
    tally = collections.Counter((grade1.get((a, b), "blank"), (a, b) in cal[w]) for k, a, b in key if k == "cal")
    print(w, "on level 1 pairs:", {g: f"{tally[g, True]}/{tally[g, True] + tally[g, False]}" for g in ("strong", "fair", "loose", "blank")})

both = judged["J"].keys() & judged["K"].keys()
one = judged["J"].keys() ^ judged["K"].keys()
grade = {p: "strong" if p in both else "fair" if p in one else "loose" for p in both | one | mine.keys()}
print("grades", collections.Counter(grade.values()), "| mine:", collections.Counter(grade[p] for p in mine), "| agreed but not mine:", sorted(both - mine.keys()))
print("I called it a failure:", {p: grade.get(p, "neither") for p in failed})
share = lambda p: bool(parents[p[0]] & parents[p[1]])
every = list(itertools.combinations(P, 2))
for name, s in (("strong", both), ("fair", one)):
    k = sum(map(share, s)); n = sum(map(share, every))
    print(name, f"with a common parent {k}/{len(s)}; rate {k / n:.0%} of {n} such pairs against {(len(s) - k) / (len(every) - n):.1%} of the rest")
print("strong without a common parent:", [(p, P[p[0]]["q"], P[p[1]]["q"]) for p in sorted(both) if not share(p)])
print("crossings, strong:", [p for p in sorted(both) if (p[0] in VALUE) != (p[1] in VALUE)], "fair:", [p for p in sorted(one) if (p[0] in VALUE) != (p[1] in VALUE)])
G = nx.Graph(); G.add_nodes_from(P); G.add_edges_from(both)
print("pieces:", sorted((sorted(c) for c in nx.connected_components(G)), key=len, reverse=True))
