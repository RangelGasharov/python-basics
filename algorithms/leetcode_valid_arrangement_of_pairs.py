from collections import defaultdict
from typing import List


def valid_arrangement(pairs: List[List[int]]) -> List[List[int]]:
    graph = defaultdict(list)
    in_out_deg = defaultdict(int)

    for start, end in pairs:
        graph[start].append(end)
        in_out_deg[start] += 1
        in_out_deg[end] -= 1

    start_node = pairs[0][0]
    for node in in_out_deg:
        if in_out_deg[node] == 1:
            start_node = node
            break

    path = []

    def dfs(curr):
        while graph[curr]:
            next_node = graph[curr].pop()
            dfs(next_node)
            path.append((curr, next_node))

    dfs(start_node)
    return path[::-1]


print(valid_arrangement([[5, 1], [4, 5], [11, 9], [9, 4]]))
print(valid_arrangement([[1, 3], [3, 2], [2, 1]]))
print(valid_arrangement([[1, 2], [1, 3], [2, 1]]))
