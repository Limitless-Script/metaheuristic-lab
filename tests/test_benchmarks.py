import numpy as np
import pytest

from metaheuristic_lab.benchmarks import BENCHMARKS, Rastrigin, Sphere, get_benchmark
from metaheuristic_lab.core.problem import Problem

ALL_NAMES = sorted(BENCHMARKS)


@pytest.mark.parametrize("name", ALL_NAMES)
def test_every_benchmark_is_a_problem(name):
    assert isinstance(get_benchmark(name, 3), Problem)


@pytest.mark.parametrize("name", ALL_NAMES)
def test_the_optimum_is_at_the_origin(name):
    problem = get_benchmark(name, 5)
    assert problem.evaluate(np.zeros(5)) == pytest.approx(problem.optimum)


@pytest.mark.parametrize("name", ALL_NAMES)
def test_bounds_have_one_entry_per_variable(name):
    problem = get_benchmark(name, 7)
    assert problem.lower.shape == problem.upper.shape == (7,)
    assert np.all(problem.lower < problem.upper)


def test_clip_pulls_a_point_back_into_the_box():
    problem = Sphere(2, bound=1.0)
    np.testing.assert_array_equal(problem.clip(np.array([5.0, -5.0])), [1.0, -1.0])


def test_random_point_lands_inside_the_box():
    problem = Sphere(4, bound=2.0)
    point = problem.random_point(np.random.default_rng(0))
    assert np.all(point >= problem.lower)
    assert np.all(point <= problem.upper)


def test_sphere_matches_the_formula():
    assert Sphere(3).evaluate(np.array([1.0, -2.0, 3.0])) == pytest.approx(14.0)


def test_rastrigin_at_integer_points_reduces_to_a_sum_of_squares():
    """cos(2*pi*k) = 1 at every integer k, so the ripple term cancels out."""
    problem = Rastrigin(2)
    assert problem.evaluate(np.array([1.0, 0.0])) == pytest.approx(1.0)
    assert problem.evaluate(np.array([2.0, -1.0])) == pytest.approx(5.0)


def test_rastrigin_is_worse_between_integer_points_than_on_them():
    """This is the ripple that creates the local minima."""
    problem = Rastrigin(1)
    assert problem.evaluate(np.array([1.5])) > problem.evaluate(np.array([1.0]))


def test_unknown_benchmark_says_which_ones_exist():
    with pytest.raises(KeyError, match="rastrigin, sphere"):
        get_benchmark("ackley", 2)


@pytest.mark.parametrize("bad_dimension", [0, -1])
def test_dimension_must_be_at_least_one(bad_dimension):
    with pytest.raises(ValueError, match="dimension must be >= 1"):
        Sphere(bad_dimension)


def test_bound_must_be_positive():
    with pytest.raises(ValueError, match="bound must be > 0"):
        Rastrigin(2, bound=0.0)
