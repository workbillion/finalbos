
def sniper_signal(price, volume):
    if volume > 120:
        return "long", 80
    if volume > 70:
        return "short", 65
    return None, 50
