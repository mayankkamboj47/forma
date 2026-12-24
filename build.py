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


first = {p["id"]: p for p in jsonl("problems.jsonl")}
problems = first | {p["id"]: p for p in jsonl("added.jsonl")}
walk = jsonl("walk.jsonl")
pairs = rows("pairs.txt", 2)
failures = rows("failures.txt", 1)
passed = {"middle": set(), "strict": set()}
for name in passed:
    passed[name] |= {(r["a"], r["b"]) for r in jsonl(f"judges/{name}.jsonl") if r["collapse"]}
for r in jsonl("judges/sample.jsonl"):
    for letter, name in (("B", "middle"), ("C", "strict")):
        if letter in r["passed"]:
            passed[name].add((r["a"], r["b"]))
by_judges = jsonl("judges/added.jsonl")
for r in by_judges:
    for letter, name in (("B", "middle"), ("C", "strict")):
        if letter in r["passed"]:
            passed[name].add((r["a"], r["b"]))
GRADES = {2: "strong", 1: "fair", 0: "loose"}
# links to the added problems come from the judges, in their words, and have no price
said = {tuple(map(int, r[1].split())): r[2:] for r in ([x.strip() for x in line.split("|")] for line in open("wording.txt") if line.startswith("1 "))}  # judges' merges I have put more plainly
pairs += [(r["a"], r["b"], said.get((r["a"], r["b"]), [r["B" if "B" in r else "C"]["one"]])[0], None) for r in by_judges]
grade = {p[:2]: GRADES[sum(p[:2] in s for s in passed.values())] for p in pairs}
assert passed["middle"] | passed["strict"] <= set(grade)
kept = [p for p in pairs if grade[p[:2]] != "loose"]
strong = [p for p in pairs if grade[p[:2]] == "strong"]
breaks = {(a, b): (kind, text) for a, b, kind, text in rows("breaks.txt", 2)}
sample = rows("blank_sample.txt", 3)

# --- checks -----------------------------------------------------------------
assert list(problems) == list(range(1, len(problems) + 1))
order = [(w["from"], MOVES.index(w["move"])) for w in walk]
full = [(n, m) for n in first for m in range(4)]
assert order == full[: len(order)], "walk is not strictly breadth-first"
found, depth, new, hits = SEEDS, {i: 0 for i in range(1, SEEDS + 1)}, [], []
for w in walk:
    if w["to"] > found:
        assert w["to"] == found + 1, w
        found, depth[w["to"]] = w["to"], depth[w["from"]] + 1
        new.append(w)
    else:
        hits.append(w)
assert found == len(first)
listed = [(a, b) for a, b, *_ in pairs + failures]
assert len(set(listed)) == len(listed), [k for k, c in Counter(listed).items() if c > 1]
assert all(1 <= a < b <= len(problems) for a, b in listed)

breaks |= {(r["a"], r["b"]): ("-", (said.get((r["a"], r["b"]), [])[1:] or [r["B" if "B" in r else "C"]["part"]])[0]) for r in by_judges}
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


G = graph(kept)
stable, sizes, mod = often_together(G)
strict, _, strict_mod = often_together(graph(strong))
# a group counts only if its problems stay together with the strong links alone and with the fair ones added
S = nx.Graph(stable & strict)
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
    f.write("# The problems\n\nThe first 49 are in the order the first walk found them. The rest were found by at least two of the other walks and missed by the first. Generated by `build.py`.\n")
    for n, p in problems.items():
        f.write(f"\n## {Q(n)}\n\n- **Assumes:** {p['assumes']}\n- **Why it's hard:** {p['hard']}\n")
        if n in came:
            f.write(f"- **Found from {came[n]['from']}** by *{came[n]['move']}*: {came[n]['why']}\n")
        elif n > len(first):
            f.write(f"- **Found by other walks:** {', '.join(x[0] for x in p['found'].split())}\n")
        else:
            f.write("- **Starting question**\n")
RANK = {"strong": 0, "fair": 1}
with open("pairs.md", "w") as f:
    f.write("# The pairs\n\nEach pair, the one problem it collapses into, where the two stop being the same, and what the "
            f"collapse has to grant. Two judges went through every one of these without knowing which had been linked. Links to problems 50 and up are in the judges' own words. **Strong** ({len(strong)}) means both "
            f"accepted it, **fair** ({len(kept) - len(strong)}) means one did. The {len(pairs) - len(kept)} that neither accepted are listed as loose "
            "further down. Generated by `build.py`.\n")

    def entry(a, b, one, price, tag=""):
        return (f"\n**with {Q(b)}**{tag}\n\n- **One problem:** {one}\n- **They part:** {breaks[a, b][1]}\n" + (f"- **Price:** {price}\n" if price else ""))

    for links, heading in ((kept, None), ([p for p in pairs if grade[p[:2]] == "loose"], "# Loose links\n\nNeither judge accepted these.\n")):
        if heading:
            f.write("\n" + heading)
        by = defaultdict(list)
        for a, b, one, price in links:
            by[a].append((b, one, price))
        for a in sorted(by):
            f.write(f"\n## {Q(a)}\n")
            for b, one, price in sorted(by[a], key=lambda x: (RANK.get(grade[a, x[0]], 2), x[0])):
                f.write(entry(a, b, one, price, "" if heading else f" ({grade[a, b]})"))
    f.write("\n# Collapses that fail\n")
    for a, b, why in failures:
        f.write(f"\n**{Q(a)}** / **{Q(b)}**\n\n{why}\n")
count = Counter(breaks[p[:2]][0] for p in kept)
with open("breaks.md", "w") as f:
    f.write("# Where they part\n\nStrong and fair links only. Every linked pair runs together for a while and then splits. These are the splits that kept "
            "coming back. The other " + str(count["-"]) + " are one of a kind or not sorted yet; they are in [pairs.md](pairs.md). Generated by `build.py`.\n")
    for kind, (name, gloss) in sorted(KINDS.items(), key=lambda kv: (kv[0] == "none", -count[kv[0]])):
        f.write(f"\n## {name} ({count[kind]})\n\n{gloss}\n")
        for (a, b), (k, text) in sorted(breaks.items()):
            if k == kind and grade[a, b] != "loose":
                f.write(f"\n**{Q(a)}** / **{Q(b)}**\n\n{text}\n")
with open("clusters.md", "w") as f:
    f.write("# The clusters\n\nComputed from the links in `pairs.txt`, with no topic labels. These are the groups that "
            f"held together in at least three quarters of {RUNS} runs, both with the strong links alone and with the fair ones "
            "added. Generated by `build.py`.\n")
    for i, c in enumerate(clusters, 1):
        f.write(f"\n## Cluster {i}\n\n" + "".join(f"- {Q(n)}\n" for n in c))
    f.write("\n## In no stable cluster\n\n" + "".join(f"- {Q(n)}\n" for n in loose))
    f.write("\n# Collapses that came up more than once\n")
    again = defaultdict(list)
    for a, b, one, _ in kept:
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
print(f"runs by count {dict(sizes)}; modularity {sum(mod)/RUNS:.2f} vs shuffled {sum(null)/50:.2f} (strong links only {sum(strict_mod)/RUNS:.2f})")
steps = {tuple(sorted((w['from'], w['to']))) for w in walk}
collapsed = {(a, b) for a, b, *_ in pairs}
print(f"walk steps that are also collapses: {len(steps & collapsed)}/{len(steps)}; collapses not on a walk step: {len(collapsed - steps)}")
print("most linked:", [(n, d) for n, d in sorted(G.degree, key=lambda x: -x[1])[:10]])
print("least linked:", [(n, d) for n, d in sorted(G.degree, key=lambda x: x[1])[:8]])
print(f"chance that two neighbours of a problem also collapse: {nx.transitivity(G):.0%}")
print("breaks:", dict(count.most_common()))
carry = Counter(n for p in kept if breaks[p[:2]][0] == "stake" for n in p[:2])
print("grades:", dict(Counter(grade.values())))
print("problems whose links most often break at a stake:", [(n, c, G.degree[n]) for n, c in carry.most_common(8)])
for n in "12":
    s = [r[3] for r in sample if r[2] == n]
    print(f"blank sample after pass {n}: {s.count('missed')}/{len(s)} missed")
for name, links in (("strong", strong), ("strong and fair", kept)):
    g = graph(links)
    print(f"hinge, {name} links: with 39 removed, 1 still reaches 12:", nx.has_path(nx.restricted_view(g, [39], []), 1, 12))
for i, c in enumerate(clusters, 1):
    print(i, c)
print("loose", loose)
