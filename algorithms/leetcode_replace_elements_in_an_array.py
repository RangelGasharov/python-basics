from collections import defaultdict


def array_change(nums: list[int], operations: list[list[int]]) -> list[int]:
    position = defaultdict()

    for i, value in enumerate(nums):
        position[value] = i

    for old, new in operations:
        index = position[old]
        nums[index] = new
        position[new] = index

    return nums


print(array_change([1, 2, 4, 6], [[1, 3], [4, 7], [6, 1]]))
print(array_change([1, 2], [[1, 3], [2, 1], [3, 2]]))
