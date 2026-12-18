from itertools import accumulate
from typing import List


def minimum_cost(nums: List[int], cost: List[int], k: int) -> int:
    n = len(nums)
    N = [0, *accumulate(nums)]
    S = [*accumulate(cost[::-1])][::-1]

    dp = [0] * (n + 1)
    for j in range(1, n + 1):
        dp[j] = min(dp[i] + (N[j] - N[i] + k) * S[i] for i in range(j))

    return dp[n]


print(minimum_cost([3, 1, 4], [4, 6, 6], 1))
print(minimum_cost([4, 8, 5, 1, 14, 2, 2, 12, 1], [7, 2, 8, 4, 2, 2, 1, 1, 2], 7))
