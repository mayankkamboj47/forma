"""Do links between minds and what matters go anywhere but through hurting and minding? Run from the repo root.
Written before the judges' answers were in."""
import collections, json
import networkx as nx

jl = lambda f: [json.loads(line) for line in open(f) if line.strip()]
side = {(w, i): s for w, i, s in json.load(open("hinge/sides.json"))}
q = {("M", p["id"]): p["q"] for p in jl("problems.jsonl") + jl("added.jsonl")}
for w in "GH":
    q |= {(w, p["id"]): p["q"] for p in jl(f"walks/{w}_problems.jsonl")}
ok = {}
add = jl("judges/sample.jsonl") + jl("judges/added.jsonl")
for w, f in (("B", "middle"), ("C", "strict")):
    ok[w] = {(r["a"], r["b"]) for r in jl(f"judges/{f}.jsonl") if r["collapse"]} | {(r["a"], r["b"]) for r in add if w in r["passed"]}
strong, fair = ok["B"] & ok["C"], ok["B"] ^ ok["C"]
crosses = lambda p: (side["M", p[0]] == "is") != (side["M", p[1]] == "is")
new = {}
for part in ("first", "other"):
    key = json.load(open(f"hinge/cross_{part}_key.json"))
    new[part] = {w: {tuple(key[r["n"] - 1]): r for r in jl(f"hinge/{w}_cross_{part}.jsonl")} for w in "JK"}
    # the bar, on pairs from my map that don't cross and whose grade is known
    for w in "JK":
        t = collections.Counter()
        for v, a, b in key:
            if v == "M" and not crosses((a, b)):
                g = "strong" if (a, b) in strong else "fair" if (a, b) in fair else "refused"
                t[g, (v, a, b) in new[part][w]] += 1
        print(part, w, "bar:", {g: f"{t[g, True]}/{t[g, True] + t[g, False]}" for g in ("strong", "fair", "refused")})

norm = lambda p: tuple(sorted(p))
got = {w: {norm(p[1:]) for p in new["first"][w] if crosses(p[1:])} for w in "JK"}
both, one = got["J"] & got["K"], got["J"] ^ got["K"]
old = {p for p in strong if crosses(p)}
print("\nmy map: crossings agreed before", sorted(old), "| agreed now", len(both), "| one judge now", len(one))
print("came back:", sorted(old & both), "with one judge:", sorted(old & one), "gone:", sorted(old - both - one))
show = lambda p: f"{p} {q['M', p[0]]} // {q['M', p[1]]}"
for p in sorted(both):
    r = new["first"]["J"].get(("M", *p)) or new["first"]["J"].get(("M", p[1], p[0]))
    print("  ", show(p), "| before:", "strong" if p in strong else "fair" if p in fair else "no", "|", r["one"])
main = {8, 12, 29, 30, 38, 52, 57, 58, 63}
inside = {p for p in strong if not crosses(p)}
for name, links in (("agreed now", both), ("agreed both times", both & old)):
    g = nx.Graph(); g.add_nodes_from(range(1, 65)); g.add_edges_from(inside | links)
    for cut in ([], [39]):
        h = g.copy(); h.remove_nodes_from(cut)
        reach = nx.node_connected_component(h, 1) & main
        print(name, "without 39" if cut else "with 39", "- from 1, reaches in the main group:", sorted(reach))
print("doors into the main group (agreed now):", sorted(p for p in both if set(p) & main))
for w in "GH":
    g = {j: {norm(p[1:]) for p in new["other"][j] if p[0] == w} for j in "JK"}
    b, o = g["J"] & g["K"], g["J"] ^ g["K"]
    n = sum(1 for k in json.load(open("hinge/cross_other_key.json")) if k[0] == w)
    print(f"\nwalk {w}: {n} crossing pairs, both accept {len(b)}, one accepts {len(o)}")
    for p in sorted(b):
        r = new["other"]["J"].get((w, *p)) or new["other"]["J"].get((w, p[1], p[0]))
        print("  ", p, q[w, p[0]], "//", q[w, p[1]], "|", side[w, p[0]], side[w, p[1]], "|", r["one"], "|", r["part"])
