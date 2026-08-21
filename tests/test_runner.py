import pytest

from metaheuristic_lab.algorithms import HillClimbing
from metaheuristic_lab.benchmarks import Sphere
from metaheuristic_lab.experiments import run_experiment, summarise


def small_experiment(runs=10, base_seed=1):
    optimizer = HillClimbing(step_size=0.2, max_evaluations=300)
    return run_experiment(optimizer, Sphere(3), base_seed, runs)


def test_summary_reports_the_spread_in_order():
    summary, results = small_experiment()
    assert len(results) == 10
    assert summary.best <= summary.median <= summary.worst
    assert summary.iqr >= 0


def test_summary_records_what_the_experiment_was():
    summary, _ = small_experiment()
    assert summary.problem == "sphere"
    assert summary.dimension == 3
    assert summary.runs == 10
    assert summary.evaluations_per_run == 300


def test_the_whole_experiment_is_repeatable_from_the_base_seed():
    assert small_experiment(base_seed=99)[0].median == small_experiment(base_seed=99)[0].median


def test_metrics_are_averaged_over_the_runs():
    summary, results = small_experiment(runs=5)
    expected = sum(r.metrics["acceptance_rate"] for r in results) / 5
    assert summary.metrics["acceptance_rate"] == pytest.approx(expected)


def test_as_row_produces_a_markdown_row():
    summary, _ = small_experiment(runs=3)
    row = summary.as_row()
    assert row.startswith("| ")
    assert row.endswith(" |")
    assert row.count("|") == 6


def test_summarise_rejects_an_empty_list():
    with pytest.raises(ValueError, match="cannot summarise an empty list"):
        summarise([], Sphere(2), base_seed=1)
