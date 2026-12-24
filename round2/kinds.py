"""Which question is settled at the spot where two part, ours or the look-alike? Run from the repo root."""
import json, os
from collections import Counter
key = json.load(open("round2/kinds_key.json"))  # walker, our question, whether ours was shown as Y
fell = {w: {r["from"]: r for r in map(json.loads, open(f"round2/{w}_fell.jsonl"))} for w in "AB"}
P = {p["id"]: p["q"] for f in ("problems.jsonl",) for p in map(json.loads, open(f))}
S = {}
for w in ("S1", "S2"):
    if os.path.exists(f"round2/{w}_kinds.jsonl"):
        S[w] = {}
        for r in map(json.loads, open(f"round2/{w}_kinds.jsonl")):
            k = key[r["n"] - 1]; st = r["settled"]
            S[w][k[0], k[1]] = ("both" if st == "both" else "neither" if st == "neither" else "ours" if (st == "y") == k[2] else "other", r["kind"])
for w, s in S.items():
    print(w, "settled:", dict(Counter(v[0] for v in s.values())), "of", len(s))
    for kind, n in Counter(v[1] for v in s.values()).most_common():
        print("  ", n, kind, "|", dict(Counter(v[0] for v in s.values() if v[1] == kind)))
    print("  ours settled, the other open:")
    for k in sorted(s, key=lambda k: k[1]):
        if s[k][0] == "ours": r = fell[k[0]][k[1]]; print("    ", *k, P[k[1]][:70], "/", r["other"][:70], "/", r["until"])
if len(S) == 2:
    both = {k: S["S1"][k][0] for k in S["S1"] if S["S1"][k][0] == S["S2"][k][0]}
    print("same answer from both sorters:", len(both), "of 98:", dict(Counter(both.values())))
