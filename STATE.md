# STATE

Last updated: 2026-08-21.

## Where the project is

Phase 0, foundations. No algorithm is implemented yet.

## Done

Repository documents are in place: README, ROADMAP, AGENTS, DECISIONS,
EXPERIMENTS, RESEARCH.

The Python project is set up with uv:

- `pyproject.toml` on Python 3.14, with numpy as the only runtime dependency, an
  `analysis` extra for matplotlib, pandas and scipy, and a `dev` group for
  pytest, ruff, mypy and pre-commit.
- `uv.lock` and `.python-version` committed.
- ruff for linting and formatting, mypy in strict mode over `src`, pytest with
  `slow` and `experiment` markers, coverage.
- `Makefile`, `.pre-commit-config.yaml`, a GitHub Actions workflow, `.env.example`.

The `metaheuristic_lab` package holds the shared building blocks:

- `core.problem.Problem`, the base class for minimisation problems. It stores the
  name, dimension and box bounds and asks a subclass only for `evaluate`.
- `core.optimizer.Optimizer`, with `optimize(problem, seed)` and `parameters()`.
- `core.result.OptimizationResult`, which records the experiment checklist from
  AGENTS.md.
- `core.seed`, with `make_rng` and `seed_sequence` for repeatable runs.

There is an `mhlab` command stub, and `make check` passes.

## Next

Write up the Phase 0 theory in `docs/theory/`: algorithm, heuristic,
metaheuristic, exact against approximate methods, and exploration against
exploitation. Nothing gets implemented until that is done (AGENTS.md
principle 1).

After that, Phase 1 covers the search space, the objective function and local
against global optima, followed by hill climbing as the first `Optimizer` with a
matching experiment.
