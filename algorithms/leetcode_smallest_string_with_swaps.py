def smallest_string_with_swaps(s: str, pairs: list[list[int]]) -> str:
    n = len(s)
    p = list(range(n))
    sz = [1] * n

    def find(x):
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x

    for a, b in pairs:
        ra, rb = find(a), find(b)
        if ra != rb:
            if sz[ra] < sz[rb]:
                ra, rb = rb, ra
            p[rb] = ra
            sz[ra] += sz[rb]

    groups = {}
    for i in range(n):
        r = find(i)
        if r in groups:
            groups[r].append(i)
        else:
            groups[r] = [i]

    result = list(s)
    for idx in groups.values():
        if len(idx) == 1:
            continue
        for i, c in zip(idx, sorted([s[i] for i in idx])):
            result[i] = c
    return "".join(result)


print(smallest_string_with_swaps("dcab", [[0, 3], [1, 2]]))
print(smallest_string_with_swaps("dcab", [[0, 3], [1, 2], [0, 2]]))
print(smallest_string_with_swaps("cba", [[0, 1], [1, 2]]))
