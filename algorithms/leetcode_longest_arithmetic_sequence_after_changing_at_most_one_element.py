from cmath import nan
from typing import List

from jsonpointer import pairwise


def longest_arithmetic(nums: List[int]) -> int:
    d = [nan, *(b - a for a, b in pairwise(nums)), nan]
    m = len(d)
    left, right = [1] * m, [1] * m

    for j in range(1, m):
        if d[j] == d[j - 1]:
            left[j] = left[j - 1] + 1

    for j in range(m - 2, -1, -1):
        if d[j] == d[j + 1]:
            right[j] = right[j + 1] + 1

    result = max(left) + 1
    for j in range(1, m - 2):
        s = d[j] + d[j + 1]
        l = left[j - 1] if 2 * d[j - 1] == s else 0
        r = right[j + 2] if 2 * d[j + 2] == s else 0
        result = max(result, l + 2 + r)

    return min(result, len(nums) - 1) + 1


print(longest_arithmetic([9, 7, 5, 10, 1]))
print(longest_arithmetic([1, 2, 6, 7]))
