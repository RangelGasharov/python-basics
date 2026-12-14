import numpy as np


def count_pyramids(grid: list[list[int]]) -> int:
    g = np.asarray(grid, dtype=np.int32)
    if g.shape[0] < 2 or g.shape[1] < 3:
        return 0

    def count(G):
        h = G.copy()
        for r in range(1, G.shape[0]):
            p = h[r - 1]
            h[r, 1:-1] = G[r, 1:-1] * (np.minimum(np.minimum(p[:-2], p[1:-1]), p[2:]) + 1)
        return int(h.sum() - G.sum())

    return count(g[::-1]) + count(g)


print(count_pyramids([[0, 1, 1, 0], [1, 1, 1, 1]]))
print(count_pyramids([[1, 1, 1], [1, 1, 1]]))
print(count_pyramids([[1, 1, 1, 1, 0], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [0, 1, 0, 0, 1]]))
