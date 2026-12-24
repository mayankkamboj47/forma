"""Lay the problems out as a picture and write map/index.html. Run from the repo root after build.py and round2/combine.py."""
import json, sys
sys.path.insert(0, "map")
from layout import layout

SHORT = dict(enumerate("""Is x conscious?|Does x feel pain?|Aware of its pain?|Being a bat|Degrees of consciousness|Other minds|A copy that isn't conscious|Must it be conscious to matter?|A pain nobody feels|Is my pain like yours?|Same feeling, other stuff|What makes pain bad?|A me, or just experiences?|Wrong about my feeling?|Noticing the noticing|Seeing red for the first time|Knowing before having|Anything outside me?|The view from nowhere|Blurry edges|Minds per brain|The first experience|Are my memories true?|Meaning the same by "pain"|How to treat it if unsure?|Imaginable, so possible?|Is my copy me?|Do feelings do anything?|Mattering to no one|Bad if I never find out?|Weighing sufferings|Is pain how it feels?|Red with nobody looking|A difference that never shows|Replaced part by part|Which program is it running?|From 'is' to 'should'|Whose pain is it?|Pain you don't mind|A thing and its features|Are my choices mine?|What a thought is about|Anything I can't get wrong?|My word against a scan|Where do reasons stop?|A thought about itself|Fact or knack?|Will the future be like the past?|Choosing the unknown|Acts as if it felt|Worse if you know it?|A world without pain|Whole and parts|One thing or several?|A group with a mind|Blaming a group|Wronging the dead|Painless killing|Does noticing change it?|Feels more, matters more?|Aware of itself?|Wrong that I'm conscious?|Is pain always bad?|Hidden in my own mind""".split("|"), 1))
BELIEVE = {44, 48, 88, 112, 140, 142, 144, 151}  # about what to believe: the sorters put these with what matters, and I don't count them there
SIX = {(10, 31): 6, (12, 39): 6, (17, 49): 6, (39, 63): 6, (55, 56): 6, (13, 38): 5, (29, 33): 5, (37, 48): 5, (51, 59): 5, (53, 56): 5,
       (5, 22): 2, (8, 12): 2, (31, 60): 2}  # how many of six judges accept these: hinge/ for the first ten, round2/ for the three that four new judges all turned down

jsonl = lambda f: [json.loads(line) for line in open(f)]
rows = lambda f: [[x.strip() for x in line.split("|")] for line in open(f) if line.strip() and not line.startswith("#")]
ids = lambda s: tuple(int(n) for n in s.split())
P = {p["id"]: p for p in jsonl("problems.jsonl") + jsonl("added.jsonl") + jsonl("round2/new.jsonl")}
SHORT |= {n: p["short"] for n, p in P.items() if "short" in p}
place = json.load(open("round2/sides_key.json"))
VALUE = {place[r["n"] - 1] for r in jsonl("round2/S1_sides154.jsonl") if r["kind"] == "matters"} - BELIEVE  # both sorters agree on every one
sample, added = jsonl("judges/sample.jsonl"), jsonl("judges/added.jsonl")
passed = {w: {(r["a"], r["b"]) for r in jsonl(f"judges/{f}.jsonl") if r["collapse"]} | {(r["a"], r["b"]) for r in sample + added if w in r["passed"]} for w, f in (("B", "middle"), ("C", "strict"))}
part = {ids(r[0]): r[2] for r in rows("breaks.txt")}
links = [(*ids(r[0]), r[1], part[ids(r[0])], r[2]) for r in rows("pairs.txt")]
said = {ids(r[1]): r[2:] for r in rows("wording.txt") if r[0] == "1"}  # judges' merges I have put more plainly
for r in added:
    j = r.get("B") or r["C"]
    links.append((r["a"], r["b"], *(said.get((r["a"], r["b"]), []) + [j["one"], j["part"]][len(said.get((r["a"], r["b"]), [])):]), ""))
links = [(*x, sum(x[:2] in passed[w] for w in "BC")) for x in links]
links = [(*x[:5], 1) if SIX.get(x[:2]) == 2 else x for x in links]
links += [(r["a"], r["b"], r["one"], r["part"], "", r["grade"]) for r in jsonl("round2/links.jsonl")]
count = {g: sum(x[5] == g for x in links) for g in (2, 1, 0)}
cross = [x[:2] for x in links if x[5] == 2 and (x[0] in VALUE) != (x[1] in VALUE)]
assert len({x[:2] for x in links}) == len(links) and set(SHORT) == set(P)
strong, weak = ([x[:2] for x in links if x[5] == g] for g in (2, 1))
SIZE = ((1240, 1500), (720, 2560))  # wide and tall: width, height
wide = layout(SHORT, set(), strong, weak, *SIZE[0], SIZE[0][0] + 8, False)
tall = layout(SHORT, set(), strong, weak, *SIZE[1], SIZE[1][1] + 8, True)
when = lambda s: s if s.startswith("when") else "when " + s
leaps = [[r["from"], r["other"], r["same"], when(r["until"]), r["here"], r["there"], r.get("shows", "")] for r in jsonl("leaps/kept.jsonl")]
data = {
    "p": [[n, P[n]["q"], SHORT[n], int(n in VALUE), P[n]["hard"], wide[n], tall[n]] for n in P],
    "l": [list(x) if x[5] else [x[0], x[1], "", "", "", 0] for x in links],  # of the ones neither judge accepts, only that I tried them
    "no": [[*ids(r[0]), r[1]] for r in rows("failures.txt")],
    "size": SIZE,
    "leaps": leaps, "first": next((i for i, r in enumerate(leaps) if "newborn" in r[1]), 0),
}
up = []
for level in (2, 3):
    q = {p["id"]: p["q"] for p in jsonl(f"level{level}/problems.jsonl")}
    key = json.load(open(f"level{level}/judge_key.json"))
    got = [{tuple(key[r["n"] - 1][1:]) for r in jsonl(f"level{level}/{w}.jsonl") if key[r["n"] - 1][0] == "new"} for w in "JK"]
    text = {ids(r[0]): r[1:3] for f in ("pairs", "missed") for r in rows(f"level{level}/{f}.txt")}
    up.append([level, [[n, q[n]] for n in q], [[*p, *text[p]] for p in sorted(got[0] & got[1])]])
data |= {"six": [[*p, n] for p, n in SIX.items()], "up": up}
text = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
open("map/index.html", "w").write(open("map/page.html").read().replace("__N__", str(len(P))).replace("__FAIR__", str(count[1])).replace("__FOUND__", open("map/found.html").read()).replace("__LEAPS__", str(len(leaps))).replace("__DATA__", text))
print(len(text), "bytes of data;", len(P), "problems,", len(VALUE), "about what matters;", count, "of the strong ones", len(cross), "cross")
