def is_prefix_string(s: str, words: list[str]) -> bool:
    i = 0

    for word in words:
        if len(word) > len(s) - i:
            return False

        for ch in word:
            if s[i] != ch:
                return False
            i += 1

        if i == len(s):
            return True

    return False


print(is_prefix_string("iloveleetcode", ["i", "love", "leetcode", "apples"]))
print(is_prefix_string("iloveleetcode", ["apples", "i", "love", "leetcode"]))
