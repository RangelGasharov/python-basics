def can_make_subsequence(s: str, t: str) -> bool:
    n = len(s)
    m = len(t)

    a = b = 0

    if n > m:
        return False

    if s in t:
        return True

    for char in t:
        if char == s[a]:
            a += 1
        a = max(a, b + 1)
        if char == s[b]:
            b += 1
        if a == n:
            return True

    return False


print(can_make_subsequence("cat", "chat"))
print(can_make_subsequence("plane", "apple"))
