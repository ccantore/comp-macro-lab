"""Log productivity from a dated sequence of unit-scale innovations."""

import numpy as np


def ar1_update(z, rho, sigma, innovation):
    """Update log productivity using the innovation dated next period."""
    return rho * z + sigma * innovation


def log_productivity(innovations, rho, sigma, *, update=ar1_update):
    """Return z[0] through z[T], where innovations[0] is dated year 1."""
    z = np.zeros(len(innovations) + 1)
    for t, innovation in enumerate(innovations):
        z[t + 1] = update(z[t], rho, sigma, innovation)
    return z
