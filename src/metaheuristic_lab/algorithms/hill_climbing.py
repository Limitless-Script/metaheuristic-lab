"""Hill climbing: the simplest search that still counts as optimisation.

The whole method is four lines of pseudocode:

    start somewhere at random
    repeat until the budget runs out:
        propose a nearby point
        move there if it is no worse

There is no memory, no population, and no way to accept a worse solution. That
makes it a useful baseline, because whatever a later algorithm achieves, we can
ask how much of it came from being cleverer than this.
See docs/theory/13-hill-climbing.md.
"""

import time
from typing import Any

import numpy as np

from metaheuristic_lab.core.optimizer import Optimizer
from metaheuristic_lab.core.problem import Problem, Vector
from metaheuristic_lab.core.result import OptimizationResult
from metaheuristic_lab.core.seed import make_rng


class HillClimbing(Optimizer):
    """Hill climbing with a Gaussian step of fixed size.

    A proposal is the current point plus random noise:
    ``x_new = clip(x + step_size * N(0, 1))``. It is accepted when its objective
    value is no worse than the current one.

    ``step_size`` is the only setting, and it decides how the search behaves.
    Small steps refine carefully but cannot cross from one valley to another.
    Large steps can jump between valleys but are usually rejected, so most of
    the budget is spent on proposals that go nowhere. Experiment E-002 measures
    this on both benchmarks.

    The step size stays fixed for the whole run. Adjusting it during the search
    is Phase 5, and a fixed baseline has to exist first (AGENTS.md principle 7).

    Args:
        step_size: standard deviation of the random step.
        max_evaluations: how many objective evaluations the run may use,
            counting the starting point.

    Raises:
        ValueError: if ``step_size`` or ``max_evaluations`` is out of range.
    """

    name = "hill_climbing"

    def __init__(self, step_size: float = 0.1, max_evaluations: int = 10_000) -> None:
        if step_size <= 0:
            raise ValueError(f"step_size must be > 0, got {step_size}")
        if max_evaluations < 1:
            raise ValueError(f"max_evaluations must be >= 1, got {max_evaluations}")

        self.step_size = step_size
        self.max_evaluations = max_evaluations

    def parameters(self) -> dict[str, Any]:
        """Return the settings stored alongside every result."""
        return {"step_size": self.step_size, "max_evaluations": self.max_evaluations}

    def optimize(self, problem: Problem, seed: int) -> OptimizationResult:
        """Run the climb on ``problem``, starting from a random point."""
        rng = make_rng(seed)
        start_time = time.perf_counter()

        current = problem.random_point(rng)
        current_fitness = problem.evaluate(current)

        evaluations = 1
        accepted = 0
        history = [current_fitness]

        while evaluations < self.max_evaluations:
            candidate = self._propose(current, rng, problem)
            candidate_fitness = problem.evaluate(candidate)
            evaluations += 1

            # "No worse" rather than "strictly better", so the search can still
            # move across a flat region instead of stopping on it.
            if candidate_fitness <= current_fitness:
                current = candidate
                current_fitness = candidate_fitness
                accepted += 1

            history.append(current_fitness)

        runtime = time.perf_counter() - start_time
        proposals = evaluations - 1

        return OptimizationResult(
            problem=problem.name,
            algorithm=self.name,
            best_x=current,
            best_fitness=current_fitness,
            seed=seed,
            iterations=proposals,
            evaluations=evaluations,
            runtime_seconds=runtime,
            parameters=self.parameters(),
            history=history,
            metrics={"acceptance_rate": accepted / proposals if proposals else 0.0},
        )

    def _propose(self, current: Vector, rng: np.random.Generator, problem: Problem) -> Vector:
        """Return a random point near ``current``, kept inside the box."""
        step = rng.normal(0.0, self.step_size, size=current.shape)
        return problem.clip(current + step)
