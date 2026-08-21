"""Test functions whose best answer is known in advance.

Knowing the optimum is what turns "the optimizer returned 41.7" into "the
optimizer was 41.7 away from the answer". Real problems rarely offer that, which
is why algorithms are calibrated on functions like these first.

Phase 1 needs two: Sphere to check that an optimizer works at all, and Rastrigin
to show what happens when there are many local minima. Rosenbrock and Ackley
arrive with the full suite in Phase 4.
"""

from metaheuristic_lab.benchmarks.rastrigin import Rastrigin
from metaheuristic_lab.benchmarks.sphere import Sphere
from metaheuristic_lab.core.problem import Problem

BENCHMARKS = {
    "sphere": Sphere,
    "rastrigin": Rastrigin,
}


def get_benchmark(name: str, dimension: int) -> Problem:
    """Return the benchmark called ``name``, built at ``dimension`` variables.

    Raises:
        KeyError: if no benchmark is registered under that name.
    """
    if name not in BENCHMARKS:
        known = ", ".join(sorted(BENCHMARKS))
        raise KeyError(f"unknown benchmark {name!r}; known benchmarks: {known}")
    return BENCHMARKS[name](dimension)


__all__ = ["BENCHMARKS", "Rastrigin", "Sphere", "get_benchmark"]
