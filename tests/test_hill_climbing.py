import numpy as np
import pytest

from metaheuristic_lab.algorithms import HillClimbing
from metaheuristic_lab.benchmarks import Rastrigin, Sphere


def test_the_same_seed_gives_the_same_run():
    optimizer = HillClimbing(step_size=0.2, max_evaluations=500)
    problem = Sphere(3)
    first = optimizer.optimize(problem, seed=11)
    second = optimizer.optimize(problem, seed=11)
    assert first.best_fitness == second.best_fitness
    np.testing.assert_array_equal(first.best_x, second.best_x)


def test_different_seeds_give_different_runs():
    optimizer = HillClimbing(step_size=0.2, max_evaluations=500)
    problem = Sphere(3)
    first = optimizer.optimize(problem, seed=1)
    second = optimizer.optimize(problem, seed=2)
    assert first.best_fitness != second.best_fitness


def test_the_result_never_gets_worse():
    """Hill climbing only accepts a candidate that is no worse than the current one."""
    result = HillClimbing(step_size=0.3, max_evaluations=800).optimize(Sphere(4), seed=3)
    assert np.all(np.diff(result.history) <= 0)


def test_the_budget_is_spent_exactly():
    result = HillClimbing(step_size=0.1, max_evaluations=250).optimize(Sphere(2), seed=5)
    assert result.evaluations == 250
    assert result.iterations == 249  # the first evaluation is the starting point
    assert len(result.history) == 250


def test_the_solution_stays_inside_the_box():
    """A step size larger than the box would escape it without clipping."""
    problem = Sphere(3, bound=1.0)
    result = HillClimbing(step_size=5.0, max_evaluations=400).optimize(problem, seed=7)
    assert np.all(result.best_x >= problem.lower)
    assert np.all(result.best_x <= problem.upper)


def test_it_solves_sphere():
    """Failing this means the implementation is broken, not that the method is weak."""
    result = HillClimbing(step_size=0.1, max_evaluations=5000).optimize(Sphere(2), seed=42)
    assert result.best_fitness < 1e-3


def test_it_gets_stuck_on_rastrigin_but_not_on_sphere():
    """The local minimum problem, checked as a test rather than claimed in prose.

    Same optimizer, same seeds, same budget. The only thing that changes is
    whether the landscape has one minimum or many.
    """
    optimizer = HillClimbing(step_size=0.1, max_evaluations=5000)
    seeds = range(20)
    sphere = [optimizer.optimize(Sphere(5), s).best_fitness for s in seeds]
    rastrigin = [optimizer.optimize(Rastrigin(5), s).best_fitness for s in seeds]

    assert max(sphere) < 1e-2
    assert min(rastrigin) > 1e-2
    # Each seed starts in a different valley, so the answers disagree with each other.
    assert np.std(rastrigin) > np.std(sphere)


def test_the_result_carries_the_experiment_checklist():
    result = HillClimbing(step_size=0.15, max_evaluations=300).optimize(Sphere(2), seed=9)
    record = result.to_record()
    assert record["problem"] == "sphere"
    assert record["algorithm"] == "hill_climbing"
    assert record["seed"] == 9
    assert record["parameters"] == {"step_size": 0.15, "max_evaluations": 300}
    assert 0.0 <= record["metrics"]["acceptance_rate"] <= 1.0


@pytest.mark.parametrize("bad_step", [0.0, -1.0])
def test_step_size_must_be_positive(bad_step):
    with pytest.raises(ValueError, match="step_size must be > 0"):
        HillClimbing(step_size=bad_step)


def test_budget_must_be_at_least_one():
    with pytest.raises(ValueError, match="max_evaluations must be >= 1"):
        HillClimbing(max_evaluations=0)


def test_a_budget_of_one_only_evaluates_the_starting_point():
    result = HillClimbing(max_evaluations=1).optimize(Sphere(2), seed=1)
    assert result.evaluations == 1
    assert result.iterations == 0
    assert result.metrics["acceptance_rate"] == 0.0
