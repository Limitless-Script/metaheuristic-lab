"""What an optimizer looks like to an experiment.

Hill climbing, GA and PSO all fit the same shape: you hand them a problem and a
random seed, and they hand back a result. Keeping that shape identical is what
lets an experiment swap one for another without changing anything else.
See docs/theory/02-metaheuristic.md.
"""

from abc import ABC, abstractmethod
from typing import Any

from metaheuristic_lab.core.problem import Problem
from metaheuristic_lab.core.result import OptimizationResult


class Optimizer(ABC):
    """Base class for optimizers.

    Hyperparameters go in ``__init__``. The search itself lives in ``optimize``,
    which always takes an explicit seed so that any run can be repeated exactly.
    """

    name: str = "optimizer"

    @abstractmethod
    def optimize(self, problem: Problem, seed: int) -> OptimizationResult:
        """Search ``problem`` using ``seed`` and return what was found."""

    @abstractmethod
    def parameters(self) -> dict[str, Any]:
        """Return the hyperparameters, to be stored with the result.

        A result without its parameters cannot be reproduced, so this is not
        optional bookkeeping.
        """
