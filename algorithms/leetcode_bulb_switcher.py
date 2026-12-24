import math


def bulb_switch(n: int) -> int:
    return math.isqrt(n)


print(bulb_switch(3))
print(bulb_switch(0))
print(bulb_switch(1))
