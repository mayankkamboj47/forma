"""The same 575 pairs in the same order, with the first 64 problems in the wording the first judges read (commit 88c593b)."""
import json, subprocess
old = {}
for f in ("problems.jsonl", "added.jsonl"):
    for line in subprocess.run(["git", "show", f"88c593b:{f}"], capture_output=True, text=True, check=True).stdout.splitlines():
        p = json.loads(line); old[p["id"]] = p["q"]
P = {p["id"]: p["q"] for f in ("problems.jsonl", "added.jsonl", "round2/new.jsonl") for p in map(json.loads, open(f))}
B = "/tmp/claude-0/s/327543968344/scratchpad/blind/"
id_of = {q: i for i, q in P.items()}
out = []
for line in open(B + "sample2.txt"):
    n, rest = line.rstrip("\n").split(". ", 1)
    a, b = (id_of[x] for x in rest.split(" /// "))
    out.append(f"{n}. {old.get(a, P[a])} /// {old.get(b, P[b])}\n")
open(B + "control2.txt", "w").writelines(out)
key = json.load(open("round2/sample_key.json"))
ch = [i for i in old if old[i] != P[i]]
print(len(ch), "of 64 worded differently;", sum(g[:3] == "old" and (a in ch or b in ch) for g, a, b in key), "of the 75 old pairs contain one")
print("lost by both:", [(old[a], P[a]) for g, a, b in key for a in (a, b) if (a, b) and g == "old2" and a in ch][:0])
