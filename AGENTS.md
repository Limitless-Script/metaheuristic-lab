# AGENTS.md

## Project

This repository is a research project on metaheuristic algorithms.

The research starts from the foundations of:

- algorithms
- heuristics
- metaheuristics

and progresses through:

- Genetic Algorithm (GA)
- Particle Swarm Optimization (PSO)
- hybrid and adaptive metaheuristics
- High-Utility Itemset Mining (HUIM)

## Research principles

1. Do not implement an algorithm before its theory is documented.
2. Every implementation must have a corresponding experiment.
3. Every experiment must have a reproducible random seed.
4. Do not claim one algorithm is better based on a single run.
5. Prefer empirical evidence over assumptions.
6. Keep theory, implementation, and experiment separate.
7. Do not introduce optimization before establishing a baseline.
8. Record important research decisions in DECISIONS.md.

## Implementation principles

- Python 3.x
- Keep implementations dependency-light.
- Prefer readable implementations over premature optimization.
- Do not copy implementations from external repositories without attribution.
- Every algorithm should expose a consistent interface.
- Tests must cover deterministic behavior where possible.

## Experiment principles

Every experiment should record:

- dataset/problem
- algorithm
- parameters
- random seed
- number of iterations
- population/swarm size
- objective/fitness
- runtime
- number of evaluations

## Before starting work

1. Read README.md.
2. Read ROADMAP.md.
3. Read STATE.md.
4. Read relevant research documentation.
5. Check DECISIONS.md before making architectural or methodological changes.

## After completing work

1. Update STATE.md.
2. Update ROADMAP.md if the research direction changed.
3. Record important decisions in DECISIONS.md.
4. Add or update experiments.
5. Do not mark a research task complete unless its evidence exists.
