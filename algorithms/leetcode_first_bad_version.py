def is_bad_version(n: int):
    return n >= 123456


def first_bad_version(self, n: int) -> int:
    l = 1
    r = n

    while l < r:
        m = l + (r - l) // 2

        if is_bad_version(m):
            r = m
        else:
            l = m + 1

    return l
