def min_deletion(s: str, k: int) -> int:
    counts = [0] * 26

    for character in s:
        counts[ord(character) - ord("a")] += 1

    counts.sort(reverse=True)
    return sum(counts[k:])


print(min_deletion("abc", 2))
print(min_deletion("aabb", 2))
print(min_deletion("yyyzz", 1))
