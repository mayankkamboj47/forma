"""Check the data, then write problems.md, pairs.md and clusters.md from it.

    pip install networkx && python3 build.py

    python3 build.py --blanks 25 [seed]   print random pairs that have no entry
"""
import itertools, json, random, sys
from collections import Counter, defaultdict
import networkx as nx

MOVES = ["under", "nudge", "turn", "stake"]
SEEDS = 4


def jsonl(path):
    return [json.loads(line) for line in open(path) if line.strip()]


def rows(path, width):
    out = []
    for line in open(path):
        if line.startswith("#") or not line.strip():
            continue
        ids, *text = [part.strip() for part in line.split("|")]
        a, b = map(int, ids.split())
        assert len(text) == width and all(text), line
        out.append((a, b, *text))
    return out


problems = {p["id"]: p for p in jsonl("problems.jsonl")}
walk = jsonl("walk.jsonl")
pairs = rows("pairs.txt", 2)
failures = rows("failures.txt", 1)
breaks = {(a, b): (kind, text) for a, b, kind, text in rows("breaks.txt", 2)}
sample = rows("blank_sample.txt", 3)
first_pass = rows("pairs.txt", 2)[: sum(1 for l in open("pairs.txt").read().split("# second pass")[0].splitlines() if l and l[0] != "#")]

# --- checks -----------------------------------------------------------------
assert list(problems) == list(range(1, len(problems) + 1))
order = [(w["from"], MOVES.index(w["move"])) for w in walk]
full = [(n, m) for n in problems for m in range(4)]
assert order == full[: len(order)], "walk is not strictly breadth-first"
found, depth, new, hits = SEEDS, {i: 0 for i in range(1, SEEDS + 1)}, [], []
for w in walk:
    if w["to"] > found:
        assert w["to"] == found + 1, w
        found, depth[w["to"]] = w["to"], depth[w["from"]] + 1
        new.append(w)
    else:
        hits.append(w)
assert found == len(problems)
listed = [(a, b) for a, b, *_ in pairs + failures]
assert len(set(listed)) == len(listed), [k for k, c in Counter(listed).items() if c > 1]
assert all(1 <= a < b <= len(problems) for a, b in listed)

assert set(breaks) == {p[:2] for p in pairs}, set(breaks) ^ {p[:2] for p in pairs}
KINDS = {
    "stake": ("Someone can lose by the answer", "Up to here it made no difference to anyone how we settled it."),
    "arrives": ("One gets its answer and the other never does", "Something can come along, or I can go and get it. For the other there is nothing to wait for."),
    "owner": ("It shows, but only to one", "What shows to nobody else shows to whoever has it."),
    "reader": ("One is up to us and the other isn't", "We can decide how to count, read or name it. The other is what it is before we do."),
    "starts": ("One stops where the other starts", "What settles the first is only the beginning of the second."),
    "wrong": ("One can be mistaken and the other can't", "A thought can miss. A feeling is just there."),
    "both": ("Two at once", "One allows a second just like the first. The other doesn't."),
    "none": ("No break found", "These may be one problem already."),
}
assert {k for k, _ in breaks.values()} <= set(KINDS) | {"-"}
for a, b, _, verdict, _ in sample:
    assert ((a, b) in {p[:2] for p in pairs}) == (verdict == "missed"), (a, b)

every = list(itertools.combinations(problems, 2))
if "--blanks" in sys.argv:
    args = sys.argv[sys.argv.index("--blanks") + 1:]
    blank = [p for p in every if p not in set(listed)]
    for a, b in random.Random(int(args[1]) if len(args) > 1 else 0).sample(blank, int(args[0])):
        print(f"{a} {b} | {problems[a]['q']}  //  {problems[b]['q']}")
    sys.exit()

# --- clusters ---------------------------------------------------------------
RUNS = 300


def graph(links):
    g = nx.Graph()
    g.add_nodes_from(problems)
    g.add_edges_from(p[:2] for p in links)
    return g


def often_together(g):
    """Pairs that land in the same cluster in at least 3/4 of the runs."""
    together, sizes, mod = Counter(), Counter(), []
    for s in range(RUNS):
        parts = nx.community.louvain_communities(g, seed=s)
        sizes[len(parts)] += 1
        mod.append(nx.community.modularity(g, parts))
        for part in parts:
            together.update(itertools.combinations(sorted(part), 2))
    return {p for p, c in together.items() if c >= 0.75 * RUNS}, sizes, mod


G = graph(pairs)
stable, sizes, mod = often_together(G)
early, _, early_mod = often_together(graph(first_pass))
# a group counts only if its problems stayed together before and after the links doubled
S = nx.Graph(stable & early)
clusters = sorted((sorted(c) for c in nx.connected_components(S)), key=lambda c: (-len(c), c))
home = {n: i for i, c in enumerate(clusters) for n in c}
loose = [n for n in problems if n not in home]
# the same graph with its links shuffled, every problem keeping its number of links
null = []
for s in range(50):
    H = G.copy()
    nx.double_edge_swap(H, nswap=5 * H.number_of_edges(), max_tries=10**6, seed=s)
    null.append(nx.community.modularity(H, nx.community.louvain_communities(H, seed=s)))

# --- pages ------------------------------------------------------------------
Q = lambda n: f"{n}. {problems[n]['q']}"
came = {w["to"]: w for w in new}
with open("problems.md", "w") as f:
    f.write("# The problems\n\nIn the order the walk found them. Generated by `build.py`.\n")
    for n, p in problems.items():
        f.write(f"\n## {Q(n)}\n\n- **Assumes:** {p['assumes']}\n- **Why it's hard:** {p['hard']}\n")
        if n in came:
            f.write(f"- **Found from {came[n]['from']}** by *{came[n]['move']}*: {came[n]['why']}\n")
        else:
            f.write("- **Starting question**\n")
with open("pairs.md", "w") as f:
    f.write("# The pairs\n\nEach pair, the one problem it collapses into, where the two stop being the same, and what the "
            "collapse has to grant. Generated by `build.py`.\n")
    by = defaultdict(list)
    for a, b, one, price in pairs:
        by[a].append((b, one, price, breaks[a, b][1]))
    for a in sorted(by):
        f.write(f"\n## {Q(a)}\n")
        for b, one, price, part in by[a]:
            f.write(f"\n**with {Q(b)}**\n\n- **One problem:** {one}\n- **They part:** {part}\n- **Price:** {price}\n")
    f.write("\n# Collapses that fail\n")
    for a, b, why in failures:
        f.write(f"\n**{Q(a)}** / **{Q(b)}**\n\n{why}\n")
count = Counter(k for k, _ in breaks.values())
with open("breaks.md", "w") as f:
    f.write("# Where they part\n\nEvery linked pair runs together for a while and then splits. These are the splits that kept "
            "coming back. The other " + str(count["-"]) + " are one of a kind; they are in [pairs.md](pairs.md). Generated by `build.py`.\n")
    for kind, (name, gloss) in sorted(KINDS.items(), key=lambda kv: (kv[0] == "none", -count[kv[0]])):
        f.write(f"\n## {name} ({count[kind]})\n\n{gloss}\n")
        for (a, b), (k, text) in sorted(breaks.items()):
            if k == kind:
                f.write(f"\n**{Q(a)}** / **{Q(b)}**\n\n{text}\n")
with open("clusters.md", "w") as f:
    f.write("# The clusters\n\nComputed from the links in `pairs.txt`, with no topic labels. These are the groups that "
            f"held together in at least three quarters of {RUNS} runs, both with the first pass of links and after "
            "the links doubled. Generated by `build.py`.\n")
    for i, c in enumerate(clusters, 1):
        f.write(f"\n## Cluster {i}\n\n" + "".join(f"- {Q(n)}\n" for n in c))
    f.write("\n## In no stable cluster\n\n" + "".join(f"- {Q(n)}\n" for n in loose))
    f.write("\n# Collapses that came up more than once\n")
    again = defaultdict(list)
    for a, b, one, _ in pairs:
        again[one].append((a, b))
    for one, ps in sorted(again.items(), key=lambda kv: -len(kv[1])):
        if len(ps) > 1:
            ids = sorted({n for p in ps for n in p})
            f.write(f"\n**{one}** ({len(ps)} pairs)\n\n" + "".join(f"- {Q(n)}\n" for n in ids))

# --- numbers ----------------------------------------------------------------
print(f"problems {len(problems)}, by depth {dict(Counter(depth.values()))}; opened {walk[-1]['from']}")
print(f"walk: {len(walk)} steps, {len(new)} new, {len(hits)} landed on a known problem")
for d in (0, 1):
    n = [w for w in walk if depth[w['from']] == d]
    h = [w for w in n if w in hits]
    print(f"  from depth {d}: {len(h)}/{len(n)} landed on a known problem")
print("  by move:", {m: f"{sum(w['move']==m for w in hits)}/{sum(w['move']==m for w in walk)}" for m in MOVES})
print(f"pairs: {len(every)} possible, {len(pairs)} collapse ({len(pairs)/len(every):.0%}), {len(failures)} noted failures")
print(f"distinct collapses: {len({p[2] for p in pairs})}")
print(f"runs by count {dict(sizes)}; modularity {sum(mod)/RUNS:.2f} vs shuffled {sum(null)/50:.2f} (first pass {sum(early_mod)/RUNS:.2f})")
steps = {tuple(sorted((w['from'], w['to']))) for w in walk}
collapsed = {(a, b) for a, b, *_ in pairs}
print(f"walk steps that are also collapses: {len(steps & collapsed)}/{len(steps)}; collapses not on a walk step: {len(collapsed - steps)}")
print("most linked:", [(n, d) for n, d in sorted(G.degree, key=lambda x: -x[1])[:10]])
print("least linked:", [(n, d) for n, d in sorted(G.degree, key=lambda x: x[1])[:8]])
print(f"chance that two neighbours of a problem also collapse: {nx.transitivity(G):.0%}")
print("breaks:", dict(count.most_common()))
carry = Counter(n for p, (k, _) in breaks.items() if k == "stake" for n in p)
print("problems whose links most often break at a stake:", [(n, c, G.degree[n]) for n, c in carry.most_common(8)])
for n in "12":
    s = [r[3] for r in sample if r[2] == n]
    print(f"blank sample after pass {n}: {s.count('missed')}/{len(s)} missed")
for i, c in enumerate(clusters, 1):
    print(i, c)
print("loose", loose)
