"""What a problem looks like to an optimizer.

Every problem in this lab is a *minimisation* problem over a box of real
numbers. Maximisation problems are written as minimisation by flipping the sign
of the objective, so that optimizers never need to ask which direction is better.
See docs/theory/11-objective-function.md.
"""

from abc import ABC, abstractmethod

import numpy as np
from numpy.typing import NDArray

# Solutions are plain numpy arrays of floats. The alias is here so the type
# hints below stay short and readable.
Vector = NDArray[np.float64]


class Problem(ABC):
    """Base class for problems.

    The base class stores the name, the number of variables and the box
    constraints, so a concrete problem only has to supply ``evaluate``.

    Attributes:
        name: short identifier written into experiment logs.
        dimension: number of decision variables.
        lower: array of lower bounds, one per variable.
        upper: array of upper bounds, one per variable.
        optimum: the known best objective value, when there is one.
    """

    # Both benchmarks in this lab have their minimum at f(0) = 0. Subclasses
    # with a different optimum override this.
    optimum: float = 0.0

    def __init__(self, name: str, dimension: int, bound: float) -> None:
        """Create a problem on the box ``[-bound, bound]`` in every dimension.

        Args:
            name: identifier used in logs.
            dimension: number of variables, at least 1.
            bound: half-width of the box, must be positive.

        Raises:
            ValueError: if ``dimension`` or ``bound`` is out of range.
        """
        if dimension < 1:
            raise ValueError(f"dimension must be >= 1, got {dimension}")
        if bound <= 0:
            raise ValueError(f"bound must be > 0, got {bound}")

        self.name = name
        self.dimension = dimension
        self.lower = np.full(dimension, -bound)
        self.upper = np.full(dimension, bound)

    @abstractmethod
    def evaluate(self, x: Vector) -> float:
        """Return the objective value of one candidate solution."""

    def random_point(self, rng: np.random.Generator) -> Vector:
        """Draw one point uniformly at random from inside the box."""
        point: Vector = rng.uniform(self.lower, self.upper)
        return point

    def clip(self, x: Vector) -> Vector:
        """Pull a point back inside the box if it has stepped outside.

        This is the "clip" strategy from docs/theory/10-search-space.md, chosen
        in DECISIONS.md D-008.
        """
        return np.clip(x, self.lower, self.upper)

    def __repr__(self) -> str:
        return f"{type(self).__name__}(dimension={self.dimension})"
