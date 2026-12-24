"""The same walk started from the everyday look-alikes. Run once, from the repo root."""
import json, random
fell = {w: {r["from"]: r for r in map(json.loads, open(f"round2/{w}_fell.jsonl"))} for w in "AB"}
rnd = random.Random(50); ids = list(range(1, 50)); rnd.shuffle(ids)
key = [(rnd.choice("AB"), i) for i in ids]
json.dump(key, open("round2/reverse_key.json", "w"))
q = [fell[w][i]["other"].replace("Is x alive?", "Is a virus alive?") for w, i in key]
open("/tmp/claude-0/s/327543968344/scratchpad/blind/everyday.txt", "w").write("".join(f"{n}. {x}\n" for n, x in enumerate(q, 1)))
print("\n".join(q[:6]))
