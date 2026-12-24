"""Place labelled problems by springs along their links, one side each of a cut, then push labels apart."""
import numpy as np

H = 28


def layout(short, value, strong, weak, W, tallness, cut, tall, seed=4, steps=1200):
    """short: {id: label}; value: ids on the 'what matters' side; strong, weak: lists of id pairs. Returns {id: [x, y, width]}."""
    rnd = np.random.default_rng(seed)
    ids = list(short); at = {n: i for i, n in enumerate(ids)}
    w = np.array([len(short[n]) * 7.3 + 22 for n in ids]); v = np.array([n in value for n in ids])
    lo = np.where(v, cut + 16, 8.0); hi = np.where(v, (tallness if tall else W) - 8.0, cut - 16)
    x = rnd.uniform(0, W, len(ids)) if tall else rnd.uniform(lo, hi)
    y = rnd.uniform(lo, hi) if tall else rnd.uniform(60, tallness - 20, len(ids))
    pos = np.stack([x, y], 1)

    def clamp():
        if tall:
            pos[:, 0] = np.clip(pos[:, 0], w / 2 + 10, W - w / 2 - 10); pos[:, 1] = np.clip(pos[:, 1], lo + H / 2 + 14, hi - H / 2)
        else:
            pos[:, 0] = np.clip(pos[:, 0], lo + w / 2, hi - w / 2); pos[:, 1] = np.clip(pos[:, 1], H / 2 + 22, tallness - H / 2 - 10)

    pull = np.zeros((len(ids), len(ids)))
    for pairs, k in ((strong, 0.018), (weak, 0.002)):
        for a, b in pairs:
            pull[at[a], at[b]] = pull[at[b], at[a]] = k
    for step in range(steps):
        d = pos[:, None] - pos[None]
        d2 = d[..., 0] ** 2 * 0.45 + d[..., 1] ** 2 + 60
        move = (d * (3000 / d2 ** 1.5 - pull)[..., None]).sum(1)
        pos += np.clip(move, -12, 12) * (1 - step / steps); clamp()
    clear = False
    for turn in range(8000):
        clear = True
        for i in rnd.permutation(len(ids)):
            ox = (w[i] + w) / 2 + 10 - abs(pos[i, 0] - pos[:, 0]); oy = H + 9 - abs(pos[i, 1] - pos[:, 1])
            hit = np.flatnonzero((ox > 0) & (oy > 0)); hit = hit[hit != i]
            for j in hit:
                clear = False
                axis, o = (1, oy[j]) if (oy[j] < ox[j] * 0.8) != (rnd.random() < 0.15) else (0, ox[j])
                s = 1 if pos[i, axis] >= pos[j, axis] else -1
                pos[i, axis] += s * (o * 0.4 + 0.5); pos[j, axis] -= s * (o * 0.4 + 0.5)
        clamp()
        if clear:
            break
    print("tall" if tall else "wide", len(ids), "labels clear of each other:", clear, "after", turn)
    return {n: [round(float(pos[i, 0])), round(float(pos[i, 1])), round(float(w[i]))] for n, i in at.items()}
