"""Running an optimizer many times and summarising what happened.

One run of a stochastic algorithm tells you almost nothing. Run it again with a
different seed and the answer changes, sometimes by a lot. So an experiment here
means many runs, and a result means a description of the spread across them
rather than a single number (DECISIONS.md D-003).
"""

from dataclasses import dataclass, field
from typing import Any

import numpy as np

from metaheuristic_lab.core.optimizer import Optimizer
from metaheuristic_lab.core.problem import Problem
from metaheuristic_lab.core.result import OptimizationResult
from metaheuristic_lab.core.seed import seed_sequence


@dataclass
class ExperimentSummary:
    """The spread of results an optimizer produced over several seeds.

    ``median`` and ``iqr`` describe the typical run. ``best`` and ``worst`` show
    how far apart the luckiest and unluckiest runs were. Quoting ``best`` on its
    own is the mistake D-003 is written to prevent.
    """

    problem: str
    algorithm: str
    dimension: int
    runs: int
    base_seed: int
    parameters: dict[str, Any]
    best: float
    median: float
    iqr: float
    worst: float
    mean: float
    std: float
    mean_runtime_seconds: float
    evaluations_per_run: int
    metrics: dict[str, float] = field(default_factory=dict)

    def as_row(self) -> str:
        """Return one Markdown table row, for pasting into EXPERIMENTS.md."""
        return (
            f"| {self.best:.6g} | {self.median:.6g} | {self.iqr:.6g} "
            f"| {self.worst:.6g} | {self.mean_runtime_seconds:.4f} |"
        )


def run_experiment(
    optimizer: Optimizer,
    problem: Problem,
    base_seed: int,
    runs: int = 30,
) -> tuple[ExperimentSummary, list[OptimizationResult]]:
    """Run ``optimizer`` on ``problem`` once per seed and summarise the results.

    Args:
        optimizer: the optimizer to run. The same object is reused for every
            run, so it must not keep state between calls.
        problem: the problem to solve.
        base_seed: one integer that all the per-run seeds are derived from, so
            the whole experiment can be repeated from it.
        runs: how many independent runs to perform.

    Returns:
        The summary, plus the individual results in seed order for anyone who
        wants to look at convergence histories.
    """
    seeds = seed_sequence(base_seed, runs)
    results = [optimizer.optimize(problem, seed) for seed in seeds]
    return summarise(results, problem, base_seed), results


def summarise(
    results: list[OptimizationResult],
    problem: Problem,
    base_seed: int,
) -> ExperimentSummary:
    """Describe the spread of a list of results from one optimizer.

    Raises:
        ValueError: if ``results`` is empty.
    """
    if not results:
        raise ValueError("cannot summarise an empty list of results")

    fitness = np.array([r.best_fitness for r in results])
    runtimes = np.array([r.runtime_seconds for r in results])

    # The interquartile range is the width of the middle half of the runs. It is
    # used instead of the standard deviation because these distributions are
    # skewed, and one unlucky run should not dominate the number.
    first_quartile, third_quartile = np.percentile(fitness, [25, 75])

    first = results[0]
    averaged_metrics = {
        name: float(np.mean([r.metrics[name] for r in results])) for name in first.metrics
    }

    return ExperimentSummary(
        problem=problem.name,
        algorithm=first.algorithm,
        dimension=problem.dimension,
        runs=len(results),
        base_seed=base_seed,
        parameters=first.parameters,
        best=float(np.min(fitness)),
        median=float(np.median(fitness)),
        iqr=float(third_quartile - first_quartile),
        worst=float(np.max(fitness)),
        mean=float(np.mean(fitness)),
        std=float(np.std(fitness, ddof=1)) if len(results) > 1 else 0.0,
        mean_runtime_seconds=float(np.mean(runtimes)),
        evaluations_per_run=first.evaluations,
        metrics=averaged_metrics,
    )
