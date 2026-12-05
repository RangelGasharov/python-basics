def resulting_string(s: str) -> str:
    stack = []
    for c in s:
        if stack and (ord(c) - ord(stack[-1])) % 26 in (1, 25):
            stack.pop()
        else:
            stack.append(c)
    return "".join(stack)


print(resulting_string("abc"))
print(resulting_string("adcb"))
print(resulting_string("zadb"))
