"""How often can a merged problem be traced back to the two it came from? Run from the repo root."""
import collections, json, os
items = json.load(open("hinge/parents_key.json"))
for w in "JK":
    if not os.path.exists(f"hinge/{w}_parents.jsonl"):
        continue
    hit, sure = collections.defaultdict(list), collections.Counter()
    for r in map(json.loads, open(f"hinge/{w}_parents.jsonl")):
        level, true, one, options = items[r["n"] - 1]
        got = {options[ord(x) - 97] for x in r["two"]}
        hit[level].append(len(got & set(true))); sure[level, r["how"]] += 1
    for level in (1, 2, 3):
        h = hit[level]
        print(w, f"level {level}: both right {h.count(2)}/{len(h)}, one right {h.count(1)}, none {h.count(0)} | sure {sure[level, 'sure']}, one {sure[level, 'one']}, guess {sure[level, 'guess']}")
