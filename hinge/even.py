"""Are pairs that cross from minds to what matters linked less often than pairs that don't? Run from the repo root."""
import json, random
jl = lambda f: [json.loads(line) for line in open(f) if line.strip()]
key = [tuple(k) for k in json.load(open("hinge/even_key.json"))]
got = {w: {key[r["n"] - 1] for r in jl(f"hinge/{w}_even.jsonl")} for w in "JK"}
SIZE = {"acc": 50, "rest": 718}  # all crossings, by whether either of the two judges before had accepted them
def rates(s, keys):
    n = {k: sum(x[0] == k for x in keys) for k in ("acc", "rest", "in")}
    y = {k: sum(x[0] == k and x in s for x in keys) for k in n}
    cross = sum(SIZE[k] * y[k] / n[k] for k in SIZE) / 768
    return y, n, cross, y["in"] / n["in"]
rnd = random.Random(0)
for name, s in (("J", got["J"]), ("K", got["K"]), ("both", got["J"] & got["K"])):
    y, n, c, i = rates(s, key)
    boot = []
    for _ in range(4000):
        k2 = [x for g in n for x in rnd.choices([k for k in key if k[0] == g], k=n[g])]
        _, _, c2, i2 = rates(s, k2)
        boot.append(i2 / c2 if c2 else 99)
    boot.sort()
    print(f"{name}: accepted before {y['acc']}/{n['acc']}, other crossings {y['rest']}/{n['rest']}, same side {y['in']}/{n['in']} | crossing {c:.1%}, same side {i:.1%}, ratio {i / c:.1f} (95% {boot[100]:.1f} to {boot[3900]:.1f})")
