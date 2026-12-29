from itertools import permutations
from typing import List


def max_profit(n: int, edges: List[List[int]], score: List[int]) -> int:
    predecessors, successors = [0] * n, [0] * n

    def add(u: int, v: int) -> None:
        before, after = predecessors[u] | 1 << u, successors[v] | 1 << v
        for i in range(n):
            if before >> i & 1:
                successors[i] |= after
            if after >> i & 1:
                predecessors[i] |= before

    for u, v in edges:
        add(u, v)

    pairs = [(u, v) for u, v in permutations(range(n), 2) if score[u] <= score[v]]
    changed = True
    while changed:
        changed = False
        for u, v in pairs:
            if not (successors[u] >> v & 1 or predecessors[u] & ~predecessors[v] or successors[v] & ~successors[u]):
                add(u, v)
                changed = True

    nodes = [(predecessors[v], predecessors[v] | 1 << v, 1 << v, score[v]) for v in range(n)]
    layer = {0: 0}
    for pos in range(1, n + 1):
        nxt = {}
        for need, care, bit, s in nodes:
            gain = pos * s
            for mask, profit in layer.items():
                if mask & care == need:
                    key, val = mask | bit, profit + gain
                    if nxt.get(key, 0) < val:
                        nxt[key] = val
        layer = nxt
    return layer[(1 << n) - 1]


print(max_profit(2, [[0, 1]], [2, 3]))
print(max_profit(3, [[0, 1], [0, 2]], [1, 6, 3]))
