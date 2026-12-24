"""Put the plainer wordings in wording.txt into the data, and write wording.md from what the judges read. Run from the repo root."""
import json, re, subprocess
JUDGED = "88c593b"  # the last commit with the wording the judges read
FILES = {1: ["problems.jsonl", "added.jsonl"], 2: ["level2/problems.jsonl"], 3: ["level3/problems.jsonl"]}
PAIRS = {1: ["pairs.txt"], 2: ["level2/pairs.txt", "level2/missed.txt"], 3: ["level3/pairs.txt", "level3/missed.txt"]}
PROSE = ["README.md", "hinge/README.md", "level4/README.md", "map/page.html"]
INTRO = """# Reworded questions

The user read *Does anything matter apart from mattering to someone?* as asking what else is important in life besides mattering to someone. It was meant to ask whether something can matter when it matters to nobody. So every question was gone over, and then a reader who didn't know what was meant looked for ways to misread each one. That reader was told to flag too many rather than too few, and flagged 219 of 285. After those were dealt with, a second reader flagged only what one ordinary reader in five would get wrong. That was 26 of 272, and those were changed too.

**The judges read the old wording**, so their verdicts belong to it. For questions 29, 30 and 13 I checked how they had taken it, and each merge they wrote uses the meaning that was intended. I haven't checked the others that way.

The merges that only one judge accepted were reworded last, and no reader has checked those.

"""
new = {}
for line in open("wording.txt"):
    if line.strip() and line[0] != "#":
        level, ids, q = [x.strip() for x in line.split("|")][:3]
        new[int(level), tuple(map(int, ids.split()))] = q
old = lambda f: subprocess.run(["git", "show", f"{JUDGED}:{f}"], capture_output=True, text=True, check=True).stdout
was = {}
for level in FILES:
    for f in FILES[level]:
        for line in old(f).splitlines():
            if line.strip():
                p = json.loads(line); was[level, (p["id"],)] = p["q"]
    for f in PAIRS[level]:
        for line in old(f).splitlines():
            if line.strip() and line[0] != "#":
                r = [x.strip() for x in line.split("|")]; was[level, tuple(map(int, r[0].split()))] = r[1]
for line in old("judges/added.jsonl").splitlines():
    r = json.loads(line); was[1, tuple(sorted((r["a"], r["b"])))] = (r.get("B") or r["C"])["one"]
assert new.keys() <= was.keys(), new.keys() - was.keys()
swap = []
for level in FILES:
    for f in FILES[level]:
        out = []
        for line in open(f):
            p = json.loads(line); q = new.get((level, (p["id"],)))
            if q and q != p["q"]:
                swap.append((level, p["q"], q))
                a = json.dumps(p["q"], ensure_ascii=False); a = a if a in line else json.dumps(p["q"])
                line = line.replace(a, json.dumps(q, ensure_ascii=False), 1)
                assert json.loads(line)["q"] == q
            out.append(line)
        open(f, "w").write("".join(out))
    for f in PAIRS[level]:
        out = []
        for line in open(f):
            if line.strip() and line[0] != "#":
                r = line.rstrip("\n").split(" | "); q = new.get((level, tuple(map(int, r[0].split()))))
                if q:
                    r[1] = q; line = " | ".join(r) + "\n"
            out.append(line)
        open(f, "w").write("".join(out))
    if level > 1:
        s = open(f"level{level}/make.py").read()
        for l, a, b in swap:
            if l == level:
                assert s.count("\n" + a + " |") == 1, a
                s = s.replace("\n" + a + " |", "\n" + b + " |")
        open(f"level{level}/make.py", "w").write(s)
for f in PROSE:
    s = open(f).read()
    for l, a, b in sorted(swap, key=lambda x: -len(x[1])):
        if l == (3 if "level4" in f else 1):
            s = s.replace(a, b)
    open(f, "w").write(s)
with open("wording.md", "w") as f:
    f.write(INTRO)
    for level in FILES:
        f.write(f"## Level {level}\n\n| | What the judges read | Now |\n|---|---|---|\n")
        for (l, ids), q in sorted(new.items(), key=lambda x: (x[0][0], len(x[0][1]), x[0][1])):
            if l == level and was[l, ids] != q:
                f.write(f"| {'–'.join(map(str, ids))} | {was[l, ids]} | {q} |\n")
        f.write("\n")
print(len(new), "wordings;", len(swap), "questions changed this time")
