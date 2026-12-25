def flip_lights(n: int, presses: int) -> int:
    if presses == 0 or n == 0:
        return 1
    if n == 1:
        return 2
    if n == 2:
        return 3 if presses == 1 else 4
    if presses == 1:
        return 4
    return 7 if presses == 2 else 8


print(flip_lights(0, 1))
print(flip_lights(1, 1))
print(flip_lights(2, 1))
print(flip_lights(3, 1))
