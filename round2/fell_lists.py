"""Lists for the readers who check the topics that fell away. Run once, from the repo root."""
import json, random
from sample import P
B = "/tmp/claude-0/s/327543968344/scratchpad/blind/"
fell = {w: {r["from"]: r for r in map(json.loads, open(f"round2/{w}_fell.jsonl"))} for w in "AB"}
rnd = random.Random(49)
ids = list(range(1, 50))
while True:  # every spot from A also gets a spot from B that belongs to another problem
    other = ids[:]; rnd.shuffle(other)
    if all(a != b for a, b in zip(ids, other)):
        break
pairs = [(i, i) for i in ids] + list(zip(ids, other)); rnd.shuffle(pairs)
json.dump(pairs, open("round2/spots_key.json", "w"))
open(B + "spots.txt", "w").write("".join(f"{n}. {fell['A'][a]['other']} -- part {fell['A'][a]['until']}\n   /// {fell['B'][b]['other']} -- part {fell['B'][b]['until']}\n" for n, (a, b) in enumerate(pairs, 1)))
rows = [(w, i, rnd.random() < .5) for w in "AB" for i in ids]; rnd.shuffle(rows)
json.dump(rows, open("round2/kinds_key.json", "w"))
with open(B + "kinds.txt", "w") as f:
    for n, (w, i, flip) in enumerate(rows, 1):
        r = fell[w][i]; x, y = (P[i], r["here"]), (r["other"], r["there"])
        if flip: x, y = y, x
        f.write(f"{n}.\n  X: {x[0]}\n  Y: {y[0]}\n  They share: {r['same']}\n  They part {r['until']}\n  X at that spot: {x[1]}\n  Y at that spot: {y[1]}\n")
