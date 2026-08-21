r"""Sphere, the simplest test function there is."""

import numpy as np

from metaheuristic_lab.core.problem import Problem, Vector

BOUND = 5.12


class Sphere(Problem):
    r"""Sphere function, :math:`f(x) = \sum_i x_i^2`.

    One minimum, at the origin, where :math:`f = 0`. The surface is a smooth
    bowl, so following any downhill direction leads to the answer.

    Nothing about Sphere separates a good optimizer from a bad one, and that is
    the reason to keep it. If an optimizer cannot solve Sphere, the bug is in
    the code rather than in the algorithm. See
    docs/theory/11-objective-function.md.
    """

    def __init__(self, dimension: int = 2, bound: float = BOUND) -> None:
        super().__init__("sphere", dimension, bound)

    def evaluate(self, x: Vector) -> float:
        """Return the sum of squares of ``x``."""
        return float(np.sum(x**2))
