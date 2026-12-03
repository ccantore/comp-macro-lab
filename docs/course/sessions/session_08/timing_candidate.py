"""Practice report with an intentional one-period timing error."""

from solow import production


def reported_output(capital, alpha):
    """Report one output observation for every transition."""
    return production(capital[1:], 1, alpha)
