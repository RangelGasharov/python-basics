from cmath import inf


def sub_array_ranges(nums: list[int]) -> int:
    def maxima(numbers):
        total, stack = 0, [-1]
        for r, x in enumerate([*numbers, inf]):
            while len(stack) > 1 and numbers[stack[-1]] <= x:
                i = stack.pop()
                l = stack[-1]
                total += numbers[i] * (i - l) * (r - i)
            stack.append(r)
        return total

    return maxima(nums) + maxima([-x for x in nums])


print(sub_array_ranges([1, 2, 3]))
print(sub_array_ranges([1, 3, 3]))
print(sub_array_ranges([4, -2, -3, 4, 1]))
