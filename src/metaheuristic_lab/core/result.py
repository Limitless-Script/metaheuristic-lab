"""What one run of an optimizer produces."""

from dataclasses import dataclass, field
from typing import Any

import numpy as np
from numpy.typing import NDArray


@dataclass
class OptimizationResult:
    """Everything worth keeping from a single run.

    The fields follow the experiment checklist in AGENTS.md, so a result can be
    written straight into EXPERIMENTS.md without hunting for missing numbers.

    ``parameters`` holds the settings that went in (step size, budget).
    ``metrics`` holds diagnostics that came out (acceptance rate). They are kept
    apart because one is a choice and the other is a measurement.
    """

    problem: str
    algorithm: str
    best_x: NDArray[np.float64]
    best_fitness: float
    seed: int
    iterations: int
    evaluations: int
    runtime_seconds: float
    parameters: dict[str, Any] = field(default_factory=dict)
    history: list[float] = field(default_factory=list)
    metrics: dict[str, float] = field(default_factory=dict)

    def to_record(self) -> dict[str, Any]:
        """Return a plain dictionary for logging, without the solution vector.

        The vector is dropped because it is long, rarely read, and not
        comparable across problems of different dimension.
        """
        return {
            "problem": self.problem,
            "algorithm": self.algorithm,
            "best_fitness": self.best_fitness,
            "seed": self.seed,
            "iterations": self.iterations,
            "evaluations": self.evaluations,
            "runtime_seconds": self.runtime_seconds,
            "parameters": self.parameters,
            "metrics": self.metrics,
        }
