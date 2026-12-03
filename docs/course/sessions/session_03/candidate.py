"""AI-suggested capital update for students to test and repair."""


def capital_next(k, y, s, delta):
    return (1 - delta) * k + s * k
