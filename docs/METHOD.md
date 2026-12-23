# Methods and assumptions

K-means explores stop coordinates projected at latitude 30° north. Candidate shelters sit at existing stops. A sparse KD tree computes straight-line proximity. Greedy selection adds the highest uncovered service weight at each step. The comparator ranks stops by their individual service weight. Coverage counts each stop once regardless of overlaps.

For nonnegative weights the objective is monotone submodular. With k sites, the best available marginal is at least one kth of the remaining gap to an optimal k-set, by the union bound over its sites. After k rounds the greedy value is at least 1 − (1 − 1/k)^k of optimum. This is an approximation guarantee for the proxy only. Streets, barriers, footfall, existing shade and structural feasibility require independent surveys.

Select the largest silhouette score among candidate K values. Compare the chosen assignment with twenty refits after resampling rows with replacement and predicting on the original data using adjusted Rand index. Preprocessing is fixed during this stability check. Descriptive clusters do not constrain planning.

Reproducibility. Individual weight ties use ascending numeric stop ID. Marginal totals are rounded to the six decimals of the source weights and ties resolve by pinned input order.
