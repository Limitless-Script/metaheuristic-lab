import numpy as np

from metaheuristic_lab.core.result import OptimizationResult


def make_result():
    return OptimizationResult(
        problem="sphere",
        algorithm="hill_climbing",
        best_x=np.zeros(3),
        best_fitness=0.0,
        seed=7,
        iterations=100,
        evaluations=100,
        runtime_seconds=0.5,
        parameters={"step": 0.1},
        metrics={"acceptance_rate": 0.2},
    )


def test_to_record_keeps_the_checklist_fields():
    record = make_result().to_record()
    assert record["seed"] == 7
    assert record["evaluations"] == 100
    assert record["parameters"] == {"step": 0.1}
    assert record["metrics"] == {"acceptance_rate": 0.2}


def test_to_record_drops_the_solution_vector():
    """The vector is long and not comparable across problems, so it is not logged."""
    assert "best_x" not in make_result().to_record()
