"""Draw the shuffled list for the two judges of the second round. Run once, from the repo root."""
import json, random
jl = lambda f: [json.loads(line) for line in open(f) if line.strip()]
P = {p["id"]: p["q"] for f in ("problems.jsonl", "added.jsonl", "round2/new.jsonl") for p in jl(f)}
k = json.load(open("round2/sides_key.json"))
M = {k[r["n"] - 1] for r in jl("round2/S1_sides154.jsonl") if r["kind"] == "matters"}
assert M == {k[r["n"] - 1] for r in jl("round2/S2_sides154.jsonl") if r["kind"] == "matters"}
rnd = random.Random(2412)
pool = {"cross": [], "in": []}
for a in P:
    for b in P:
        if a < b and b > 64:
            pool["cross" if (a in M) != (b in M) else "in"].append((a, b))
links = json.loads(open("map/index.html").read().split('id="data">')[1].split("</script>")[0])["l"]
rows = [(g, *x) for g in pool for x in rnd.sample(pool[g], 250)]
rows += [(f"old{g}", *x) for g in (2, 1, 0) for x in rnd.sample([(l[0], l[1]) for l in links if l[5] == g], 25)]
rnd.shuffle(rows)
if __name__ == "__main__":
    print({g: len(v) for g, v in pool.items()}, len(rows), "matters", sorted(M))
    json.dump(rows, open("round2/sample_key.json", "w"))
    flip = [(b, a) if rnd.random() < .5 else (a, b) for _, a, b in rows]
    open("/tmp/claude-0/s/327543968344/scratchpad/blind/sample2.txt", "w").write("".join(f"{n}. {P[a]} /// {P[b]}\n" for n, (a, b) in enumerate(flip, 1)))
