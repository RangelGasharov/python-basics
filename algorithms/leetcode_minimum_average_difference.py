def minimum_average_difference(nums: list[int]) -> int:
    total_sum = sum(nums)
    current_sum = 0
    n = len(nums)

    minimum_difference = float("inf")
    minimum_index = 0

    for i in range(n - 1):
        current_sum += nums[i]

        current_difference = abs(current_sum // (i + 1) - (total_sum - current_sum) // (n - i - 1))
        if current_difference < minimum_difference:
            minimum_difference = current_difference
            minimum_index = i

    if total_sum // n < minimum_difference:
        minimum_index = n - 1

    return minimum_index


print(minimum_average_difference([2, 5, 3, 9, 5, 3]))
print(minimum_average_difference([0]))
print(minimum_average_difference([0, 0, 0, 0, 0]))
print(minimum_average_difference([0, 1, 0, 1, 0]))
