from typing import List


def longest_subarray(nums: List[int]) -> int:
    n = len(nums)
    if n <= 2:
        return n

    best = 2
    window_start = -(nums[0] <= nums[1])
    run_start = window_start + 1

    for i in range(2, n):
        if nums[i - 1] <= nums[i]:
            continue

        candidate_len = i - window_start
        if candidate_len > best:
            best = candidate_len

        if (nums[i - 2] <= nums[i] or
                (i + 1 < n and nums[i - 1] <= nums[i + 1])):
            window_start = run_start
        else:
            window_start = i - 1

        run_start = i

    if window_start < 0:
        return n

    candidate_len = n - window_start
    return candidate_len if candidate_len > best else best


print(longest_subarray([1, 2, 3, 1, 2]))
print(longest_subarray([2, 2, 2, 2, 2]))
