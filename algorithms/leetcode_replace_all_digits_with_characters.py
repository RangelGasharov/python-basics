def replace_digits(s: str) -> str:
    chars = list(s)

    for i in range(1, len(chars), 2):
        chars[i] = chr(ord(chars[i - 1]) + int(chars[i]))

    return "".join(chars)


print(replace_digits("a1c1e1"))
print(replace_digits("a1b2c3d4e"))
