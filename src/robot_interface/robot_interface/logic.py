def direction(y, height, deadband=0):
    delta = y - height / 2
    return 1 if delta < -deadband else -1 if delta > deadband else 0
