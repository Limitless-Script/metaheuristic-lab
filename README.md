# Metaheuristic Lab

> From algorithms to heuristics, from metaheuristics to real-world optimization.

Research and experiments on metaheuristic algorithms, from GA and PSO fundamentals to large-scale High-Utility Itemset Mining.

## Requirements

- [uv](https://docs.astral.sh/uv/) (dependency and Python version manager)
- Python 3.14, which `uv` installs for you from `.python-version`

## Setup

```bash
make install     # create the venv, install all groups, register pre-commit hooks
```

## Daily commands

```bash
make check       # lint + typecheck + tests (same as CI)
make test        # pytest, skipping tests marked `slow`
make cov         # tests with a coverage report
make format      # ruff auto-fix and format
make lock        # refresh uv.lock after changing dependencies
```

Run anything inside the project environment with `uv run <command>`.

## Layout

```
src/metaheuristic_lab/
├── core/         shared base classes: Problem, Optimizer, OptimizationResult, seeding
├── algorithms/   optimizer implementations (hill climbing, GA, PSO, hybrids)
├── benchmarks/   benchmark objective functions
├── huim/         High-Utility Itemset Mining
└── experiments/  experiment drivers and result logging
docs/theory/      theory notes, written before the code they describe
data/             input datasets (git-ignored)
results/          experiment output (git-ignored)
tests/            test suite
```

Two conventions run through everything: every problem is stated as
minimisation, and every run takes an explicit integer seed. `AGENTS.md` has the
full set of research and experiment rules.
