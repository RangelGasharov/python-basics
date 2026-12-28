import numpy as np


def min_lights(lights: list[int]) -> int:
    arr = np.asarray(lights, dtype=np.int32)
    n = arr.size
    if n == 0:
        return 0

    idx = np.flatnonzero(arr > 0)
    if idx.size == 0:
        return (n + 2) // 3

    v = arr[idx]
    left = np.maximum(0, idx - v)
    right = np.minimum(n - 1, idx + v) + 1

    diff = np.zeros(n + 1, dtype=np.int32)
    np.add.at(diff, left, 1)
    np.add.at(diff, right, -1)

    dark = np.zeros(n + 2, dtype=np.int8)
    dark[1:-1] = np.cumsum(diff[:-1]) == 0

    edges = np.diff(dark)
    starts = np.flatnonzero(edges == 1)
    ends = np.flatnonzero(edges == -1)

    gaps = ends - starts
    return int(np.sum((gaps + 2) // 3))


print(min_lights([0, 0, 0, 0]))
print(min_lights([0, 0, 0, 2, 0]))
