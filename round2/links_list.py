"""Shuffle my proposed links with random pairs for two more judges. Run once, from the repo root."""
import json, random
from sample import P, pool, rows
mine = [tuple(sorted(map(int, line.split(" | ")[0].split()))) for line in open("round2/pairs.txt") if line.strip()]
rnd = random.Random(90)
seen = set(mine) | {(a, b) for _, a, b in rows}
out = [("mine", *x) for x in mine] + [("random", *x) for x in rnd.sample([x for g in pool for x in pool[g] if x not in seen], 144)]
rnd.shuffle(out)
json.dump(out, open("round2/links_key.json", "w"))
flip = [(b, a) if rnd.random() < .5 else (a, b) for _, a, b in out]
open("/tmp/claude-0/s/327543968344/scratchpad/blind/links2.txt", "w").write("".join(f"{n}. {P[a]} /// {P[b]}\n" for n, (a, b) in enumerate(flip, 1)))
print(len(out))
