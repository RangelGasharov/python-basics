from typing import List


def max_product(nums: List[int]) -> int:
    a = b = 0

    for num in map(abs, nums):
        if num > b:
            if num > a:
                a, b = num, a
            else:
                b = num

    return a * b * 100_000


print(max_product([-5, 7, 0]))
print(max_product([-4, -2, -1, -3]))
print(max_product([0, 10, 0]))
