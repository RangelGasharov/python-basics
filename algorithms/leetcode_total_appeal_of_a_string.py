def appeal_sum(s: str) -> int:
    last = [0] * 26
    current = result = 0
    for i, ch in enumerate(s):
        c = ord(ch) - 97
        current += i + 1 - last[c]
        result += current
        last[c] = i + 1
    return result


print(appeal_sum("abbca"))
print(appeal_sum("code"))
