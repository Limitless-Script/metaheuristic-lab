"""Random numbers, handled so that every run can be repeated.

Nothing in this lab calls ``np.random.rand`` or similar. Those functions read a
hidden global state, which means two runs of the same code can differ and there
is no way to get either one back. Instead every run creates its own generator
from an integer seed that gets written into the result.
"""

import numpy as np


def make_rng(seed: int) -> np.random.Generator:
    """Return a fresh random generator seeded with ``seed``.

    Two calls with the same seed produce the same sequence of numbers, so two
    runs with the same seed produce the same answer.
    """
    return np.random.default_rng(seed)


def seed_sequence(base_seed: int, runs: int) -> list[int]:
    """Return ``runs`` seeds derived from a single ``base_seed``.

    A stochastic algorithm has to be run many times before its results mean
    anything (DECISIONS.md D-003). Deriving all the per-run seeds from one base
    seed means the whole experiment can be repeated by writing down one number.

    Using ``SeedSequence`` rather than, say, ``base_seed + i`` matters: nearby
    integers can produce correlated streams, whereas ``SeedSequence`` mixes the
    bits so the runs are properly independent.

    Raises:
        ValueError: if ``runs`` is less than 1.
    """
    if runs < 1:
        raise ValueError(f"runs must be >= 1, got {runs}")

    states = np.random.SeedSequence(base_seed).generate_state(runs, dtype=np.uint32)
    return [int(state) for state in states]
