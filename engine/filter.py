
def allow_trade(mode, confidence):
    if mode == "normal":
        return confidence >= 60
    if mode == "defensive":
        return confidence >= 70
    if mode == "recovery":
        return confidence >= 80
