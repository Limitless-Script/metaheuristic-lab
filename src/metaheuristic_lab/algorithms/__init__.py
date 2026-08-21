"""The optimizers themselves.

Phase 1 has only the baseline. The genetic algorithm (Phase 2) and particle
swarm (Phase 3) arrive once their theory is written up.
"""

from metaheuristic_lab.algorithms.hill_climbing import HillClimbing

ALGORITHMS = {"hill_climbing": HillClimbing}

__all__ = ["ALGORITHMS", "HillClimbing"]
