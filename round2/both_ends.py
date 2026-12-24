"""Leaps started from our problems and from everyday questions, in one shuffled list. 'python3 round2/both_ends.py' draws it; with 'score' it scores. Run from the repo root."""
import json, random, sys
from collections import Counter
sys.path.insert(0, "round2")
from sample import P
jl = lambda f: [json.loads(line) for line in open(f) if line.strip()]
fell = {w: {r["from"]: r for r in jl(f"round2/{w}_fell.jsonl")} for w in "ABC"}
if sys.argv[1:] == ["score"]:
    key = json.load(open("round2/ends_key.json")); S = {}
    for w in "TU":
        S[w] = {}
        for r in jl(f"round2/{w}_ends.jsonl"):
            g, i, flip = key[r["n"] - 1]; st = r["settled"]
            S[w][r["n"]] = st if st in ("both", "neither") else "start" if (st == "y") == flip else "leap"
        for g in ("ours", "everyday"):
            print(w, "started from", g, dict(Counter(S[w][n] for n in S[w] if (key[n - 1][0] == "C") == (g == "everyday"))))
    print("same answer:", sum(S["T"][n] == S["U"][n] for n in S["T"]), "of", len(S["T"]))
else:
    everyday = [fell[w][i]["other"].replace("Is x alive?", "Is a virus alive?") for w, i in json.load(open("round2/reverse_key.json"))]
    rnd = random.Random(51)
    rows = [("C", i, rnd.random() < .5) for i in fell["C"]] + [(rnd.choice("AB"), i, rnd.random() < .5) for i in fell["A"]]
    rnd.shuffle(rows); json.dump(rows, open("round2/ends_key.json", "w"))
    with open("/tmp/claude-0/s/327543968344/scratchpad/blind/ends.txt", "w") as f:
        for n, (w, i, flip) in enumerate(rows, 1):
            r = fell[w][i]; x, y = (everyday[i - 1] if w == "C" else P[i], r["here"]), (r["other"], r["there"])
            if flip: x, y = y, x
            u = r["until"]; f.write(f"{n}.\n  X: {x[0]}\n  Y: {y[0]}\n  They share: {r['same']}\n  They part {u if u.startswith('when') else 'when ' + u}\n  X at that spot: {x[1]}\n  Y at that spot: {y[1]}\n")
    print(len(rows)); [print(everyday[i - 1], "->", fell["C"][i]["other"], "|", fell["C"][i]["until"]) for i in (39, 20, 48, 43, 27, 3, 29)]
