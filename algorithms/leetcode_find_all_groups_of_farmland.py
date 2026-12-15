def find_farmland(land: list[list[int]]) -> list[list[int]]:
    m, n = len(land), len(land[0])
    result = []

    for r in range(m):
        for c in range(n):
            if land[r][c] == 1:
                if (r == 0 or land[r - 1][c] == 0) and (c == 0 or land[r][c - 1] == 0):

                    bottom, right = r, c

                    while bottom + 1 < m and land[bottom + 1][c] == 1:
                        bottom += 1

                    while right + 1 < n and land[r][right + 1] == 1:
                        right += 1

                    result.append([r, c, bottom, right])

    return result


print(find_farmland([[1, 0, 0], [0, 1, 1], [0, 1, 1]]))
print(find_farmland([[1, 1], [1, 1]]))
print(find_farmland([[0]]))
