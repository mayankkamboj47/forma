"""Lay the 64 problems out as a picture and write map/index.html. Run from the repo root after build.py."""
import json, math, random

SHORT = dict(enumerate("""Is x conscious?|Does x feel pain?|Aware of its pain?|Being a bat|Degrees of consciousness|Other minds|A copy that isn't conscious|Must it be conscious to matter?|A pain nobody feels|Is my pain like yours?|Same feeling, other stuff|What makes pain bad?|A me, or just experiences?|Wrong about my feeling?|Noticing the noticing|Seeing red for the first time|Knowing before having|Anything outside me?|The view from nowhere|Blurry edges|Minds per brain|The first experience|Are my memories true?|Meaning the same by "pain"|How to treat it if unsure?|Imaginable, so possible?|Is my copy me?|Do feelings do anything?|Mattering to no one|Bad if I never find out?|Weighing sufferings|Is pain how it feels?|Red with nobody looking|A difference that never shows|Replaced part by part|Which program is it running?|From 'is' to 'should'|Whose pain is it?|Pain you don't mind|A thing and its features|Are my choices mine?|What a thought is about|Anything I can't get wrong?|My word against a scan|Where do reasons stop?|A thought about itself|Fact or knack?|Will the future be like the past?|Choosing the unknown|Acts as if it felt|Worse if you know it?|A world without pain|Whole and parts|One thing or several?|A group with a mind|Blaming a group|Wronging the dead|Painless killing|Does noticing change it?|Feels more, matters more?|Aware of itself?|Wrong that I'm conscious?|Is pain always bad?|Hidden in my own mind""".split("|"), 1))
VALUE = {8, 12, 25, 29, 30, 31, 37, 38, 49, 51, 52, 56, 57, 58, 60, 63}  # questions about what matters, as two outsiders sorted them; the rest are about minds and things
BRIDGE = 39
SIX = {(10, 31): 6, (12, 39): 6, (17, 49): 6, (39, 63): 6, (55, 56): 6, (13, 38): 5, (29, 33): 5, (37, 48): 5, (51, 59): 5, (53, 56): 5}  # how many of six judges accept the crossings, from hinge/

jsonl = lambda f: [json.loads(line) for line in open(f)]
rows = lambda f: [[x.strip() for x in line.split("|")] for line in open(f) if line.strip() and not line.startswith("#")]
ids = lambda s: tuple(int(n) for n in s.split())
P = {p["id"]: p for p in jsonl("problems.jsonl") + jsonl("added.jsonl")}
sample, added = jsonl("judges/sample.jsonl"), jsonl("judges/added.jsonl")
passed = {w: {(r["a"], r["b"]) for r in jsonl(f"judges/{f}.jsonl") if r["collapse"]} | {(r["a"], r["b"]) for r in sample + added if w in r["passed"]} for w, f in (("B", "middle"), ("C", "strict"))}
part = {ids(r[0]): r[2] for r in rows("breaks.txt")}
links = [(*ids(r[0]), r[1], part[ids(r[0])], r[2]) for r in rows("pairs.txt")]
said = {ids(r[1]): r[2:] for r in rows("wording.txt") if r[0] == "1"}  # judges' merges I have put more plainly
for r in added:
    j = r.get("B") or r["C"]
    links.append((r["a"], r["b"], *(said.get((r["a"], r["b"]), []) + [j["one"], j["part"]][len(said.get((r["a"], r["b"]), [])):]), ""))
links = [(*x, sum(x[:2] in passed[w] for w in "BC")) for x in links]
count = {g: sum(x[5] == g for x in links) for g in (2, 1, 0)}
cross = [x[:2] for x in links if x[5] == 2 and (x[0] in VALUE) != (x[1] in VALUE)]
assert count == {2: 78, 1: 129, 0: 193} and sorted(cross) == [p for p, n in SIX.items() if n == 6] and len(SHORT) == 64


def layout(W, H, cut, tall):
    """Springs along the links, minds on one side of the cut and what matters on the other, then push labels apart."""
    rnd = random.Random(4)
    w = {n: len(SHORT[n]) * 7.3 + 22 for n in P}
    h = 28
    lo = lambda n: (cut + 16 if n in VALUE else 8)
    hi = lambda n: ((H if tall else W) - 8 if n in VALUE else cut - 16)
    pos = {n: [rnd.uniform(0, W), rnd.uniform(lo(n), hi(n))] if tall else [rnd.uniform(lo(n), hi(n)), rnd.uniform(0, H)] for n in P}

    def clamp(n):
        x, y = pos[n]
        if tall:
            x, y = min(max(x, w[n] / 2 + 10), W - w[n] / 2 - 10), min(max(y, lo(n) + h / 2 + 50), hi(n) - h / 2)
        else:
            x, y = min(max(x, lo(n) + w[n] / 2), hi(n) - w[n] / 2), min(max(y, h / 2 + 60), H - h / 2 - 10)
        if n == BRIDGE:
            x, y = (W / 2, cut - 34) if tall else (cut - w[n] / 2 - 16, H / 2)
        pos[n] = [x, y]

    for step in range(1500):
        heat = 1 - step / 1500
        move = {n: [0, 0] for n in P}
        for a in P:
            for b in P:
                if a < b:
                    dx, dy = pos[a][0] - pos[b][0], pos[a][1] - pos[b][1]
                    d2 = dx * dx * 0.45 + dy * dy + 60
                    f = (3400 if a not in VALUE and b not in VALUE else 2600) / d2
                    for n, s in ((a, 1), (b, -1)):
                        move[n][0] += s * f * dx / math.sqrt(d2); move[n][1] += s * f * dy / math.sqrt(d2)
        for a, b, *_, g in links:
            k = {2: 0.018, 1: 0.002, 0: 0}[g]
            dx, dy = pos[b][0] - pos[a][0], pos[b][1] - pos[a][1]
            for n, s in ((a, 1), (b, -1)):
                move[n][0] += s * k * dx; move[n][1] += s * k * dy
        for n in P:
            pos[n][0] += max(-12, min(12, move[n][0])) * heat; pos[n][1] += max(-12, min(12, move[n][1])) * heat
            clamp(n)
    for turn in range(6000):
        clash = False
        for a in P:
            for b in P:
                if a < b:
                    ox = (w[a] + w[b]) / 2 + 10 - abs(pos[a][0] - pos[b][0]); oy = h + 9 - abs(pos[a][1] - pos[b][1])
                    if ox > 0 and oy > 0:
                        clash = True
                        i, o = (1, oy) if (oy < ox * 0.8) != (rnd.random() < 0.15) else (0, ox)
                        s = 1 if pos[a][i] >= pos[b][i] else -1
                        pos[a][i] += s * (o * 0.4 + 0.5); pos[b][i] -= s * (o * 0.4 + 0.5)
        for n in P:
            clamp(n)
        if not clash:
            break
    print("tall" if tall else "wide", "labels clear of each other:", not clash)
    return {n: [round(x), round(y), round(w[n])] for n, (x, y) in pos.items()}


wide, tall = layout(1240, 780, 850, False), layout(720, 1240, 850, True)
data = {
    "p": [[n, P[n]["q"], SHORT[n], int(n in VALUE), P[n]["hard"], wide[n], tall[n]] for n in P],
    "l": [list(x) if x[5] else [x[0], x[1], "", "", "", 0] for x in links],  # of the ones neither judge accepts, only that I tried them
    "no": [[*ids(r[0]), r[1]] for r in rows("failures.txt")],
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
open("map/index.html", "w").write(open("map/page.html").read().replace("__DATA__", text))
print(len(text), "bytes of data;", count)
