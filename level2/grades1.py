# level 1 grades, worked out as in map/build.py
_sample, _added = jsonl("judges/sample.jsonl"), jsonl("judges/added.jsonl")
_ok = {w: {(r["a"], r["b"]) for r in jsonl(f"judges/{f}.jsonl") if r["collapse"]} | {(r["a"], r["b"]) for r in _sample + _added if w in r["passed"]} for w, f in (("B", "middle"), ("C", "strict"))}
for _r in rows("pairs.txt"):
    grade1[ids(_r[0])] = "loose"
for _p in _ok["B"] | _ok["C"]:
    grade1[_p] = "strong" if _p in _ok["B"] and _p in _ok["C"] else "fair"
