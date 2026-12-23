import numpy as np


def greedy(edges, w, k):
    residual = w.copy()
    chosen = []
    for step in range(k):
        benefit = edges @ residual
        benefit[chosen] = -1
        site = int(benefit.argmax())
        chosen.append(site)
        residual[edges[site].indices] = 0
    return chosen


def coverage(edges, w, chosen):
    mask = np.asarray(edges[chosen].sum(0)).ravel() > 0
    return 100 * w[mask].sum() / w.sum(), mask.sum()
