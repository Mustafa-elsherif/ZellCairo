from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix
from .features import features


def neighborhoods(d, radius):
    points = features(d)
    tree = cKDTree(points)
    edges = tree.sparse_distance_matrix(tree, radius, output_type="coo_matrix")
    edges.data[:] = 1
    return csr_matrix(edges)
