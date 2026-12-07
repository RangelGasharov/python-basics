def minimum_buckets(hamsters: str) -> int:
    n = len(hamsters)
    buckets = 0
    i = 0

    while i < n:
        if hamsters[i] == ".":
            i += 1
        elif i + 1 < n and hamsters[i + 1] == ".":
            buckets += 1
            i += 3
        elif i - 1 >= 0 and hamsters[i - 1] == ".":
            buckets += 1
            i += 1
        else:
            return -1

    return buckets


print(minimum_buckets("H..H"))
print(minimum_buckets(".H.H."))
print(minimum_buckets(".HHH."))
