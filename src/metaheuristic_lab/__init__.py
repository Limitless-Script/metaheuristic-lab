"""Metaheuristic Lab: code for studying heuristic and metaheuristic optimisation."""

from metaheuristic_lab.core.optimizer import Optimizer
from metaheuristic_lab.core.problem import Problem, Vector
from metaheuristic_lab.core.result import OptimizationResult
from metaheuristic_lab.core.seed import make_rng, seed_sequence

__version__ = "0.1.0"

__all__ = [
    "OptimizationResult",
    "Optimizer",
    "Problem",
    "Vector",
    "__version__",
    "make_rng",
    "seed_sequence",
]
