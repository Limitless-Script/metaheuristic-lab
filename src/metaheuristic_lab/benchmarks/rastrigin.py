r"""Rastrigin, a test function with many local minima."""

import numpy as np

from metaheuristic_lab.core.problem import Problem, Vector

BOUND = 5.12
AMPLITUDE = 10.0


class Rastrigin(Problem):
    r"""Rastrigin function.

    :math:`f(x) = A d + \sum_i [x_i^2 - A \cos(2 \pi x_i)]`, with :math:`A = 10`.

    Read it as Sphere plus a cosine ripple. The :math:`x_i^2` part is a wide
    bowl pointing at the origin, and the cosine part adds a dip near every
    integer coordinate. The result is a global minimum at :math:`f(0) = 0`
    surrounded by roughly :math:`10^d` local minima inside the standard box.

    A search that only ever moves downhill sees the nearest dip and stops there.
    That failure is what this function is here to show. See
    docs/theory/12-local-and-global-optima.md.
    """

    def __init__(self, dimension: int = 2, bound: float = BOUND) -> None:
        super().__init__("rastrigin", dimension, bound)

    def evaluate(self, x: Vector) -> float:
        """Return the Rastrigin value at ``x``."""
        ripple = x**2 - AMPLITUDE * np.cos(2.0 * np.pi * x)
        return float(AMPLITUDE * self.dimension + np.sum(ripple))
