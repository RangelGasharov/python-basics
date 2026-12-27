def traffic_signal(timer: int) -> str:
    if timer == 0:
        return "Green"
    elif timer == 30:
        return "Orange"
    elif 30 < timer <= 90:
        return "Red"
    return "Invalid"


print(traffic_signal(0))
print(traffic_signal(30))
print(traffic_signal(60))
print(traffic_signal(5))
