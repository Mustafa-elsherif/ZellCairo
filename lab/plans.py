import numpy as np
from .geometry import neighborhoods
from .design import greedy, coverage


def plans(d):
    for j, r in enumerate([250, 100, 400]):
        edges = neighborhoods(d, r)
        for i, period in enumerate(["midday", "morning", "evening", "routes"]):
            w = d[period].to_numpy(float)
            idx = greedy(edges, w, 50)
            naive = np.lexsort((d.stop_id.to_numpy(), -w))
            for k, count in enumerate([20, 5, 10, 30, 50]):
                sites = idx[:count]
                a, num = coverage(edges, w, sites)
                b, _ = coverage(edges, w, naive[:count])
                rows = [
                    [
                        d.stop_name[t],
                        int(d.routes[t]),
                        round(w[t], 1),
                        d.stop_lat[t],
                        d.stop_lon[t],
                        int(d.stop_id[t]),
                    ]
                    for t in sites
                ]
                plot = [
                    [
                        str(h),
                        round(coverage(edges, w, idx[:h])[0], 2),
                        round(coverage(edges, w, naive[:h])[0], 2),
                    ]
                    for h in range(1, count + 1)
                ]
                yield (
                    [i, j, k],
                    dict(
                        kpi=[count, num, round(a, 2), round(b, 2)],
                        rows=rows,
                        plot=plot,
                        details={"selected": sites},
                    ),
                )
