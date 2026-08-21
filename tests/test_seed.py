import numpy as np
import pytest

from metaheuristic_lab.core.seed import make_rng, seed_sequence


def test_same_seed_gives_same_numbers():
    np.testing.assert_array_equal(make_rng(42).random(10), make_rng(42).random(10))


def test_different_seeds_give_different_numbers():
    assert not np.array_equal(make_rng(1).random(10), make_rng(2).random(10))


def test_seed_sequence_is_repeatable_and_has_no_duplicates():
    seeds = seed_sequence(2024, 30)
    assert seeds == seed_sequence(2024, 30)
    assert len(set(seeds)) == 30


def test_seed_sequence_rejects_zero_runs():
    with pytest.raises(ValueError, match="runs must be >= 1"):
        seed_sequence(0, 0)
