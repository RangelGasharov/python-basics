from typing import Counter


def kth_distinct(arr: list[str], k: int) -> str:
    counts = Counter(arr)

    for s in arr:
        if counts[s] == 1:
            k -= 1
            if k == 0:
                return s

    return ""


print(kth_distinct(["d", "b", "c", "b", "c", "a"], 2))
print(kth_distinct(["aaa", "aa", "a"], 1))
print(kth_distinct(["a", "b", "a"], 3))
