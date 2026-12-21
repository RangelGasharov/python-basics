from functools import cache


def possibly_equals(s1: str, s2: str) -> bool:
    n, m = len(s1), len(s2)

    def numbers(s, i):
        return [(k, int(s[i:k])) for k in range(i + 1, min(i + 3, len(s)) + 1) if s[i:k].isdigit()]

    @cache
    def solve(i, j, d):
        if i == n and j == m:
            return d == 0
        if i < n and s1[i].isdigit():
            return any(solve(k, j, d + v) for k, v in numbers(s1, i))
        if j < m and s2[j].isdigit():
            return any(solve(i, k, d - v) for k, v in numbers(s2, j))
        if d < 0:
            return i < n and solve(i + 1, j, d + 1)
        if d > 0:
            return j < m and solve(i, j + 1, d - 1)
        return i < n and j < m and s1[i] == s2[j] and solve(i + 1, j + 1, 0)

    return solve(0, 0, 0)


print(possibly_equals("internationalization", "i18n"))
print(possibly_equals("l123e", "44"))
print(possibly_equals("a5b", "c5b"))
