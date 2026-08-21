# STATE

Last updated: 2026-08-21.

## Where the project is

Phase 0, foundations. The theory is written up. No algorithm is implemented yet.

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

- `core.problem.Problem`, the base class for minimisation problems, which stores
  the name, dimension and box bounds and asks subclasses only for `evaluate`.
- `core.optimizer.Optimizer`, the base class with `optimize(problem, seed)` and
  `parameters()`.
- `core.result.OptimizationResult`, which records the experiment checklist from
  AGENTS.md.
- `core.seed`, with `make_rng` and `seed_sequence` for repeatable runs.

There is an `mhlab` command stub, and `make check` passes.

The five Phase 0 theory notes are in `docs/theory/`, indexed by its README:
algorithm, heuristic, metaheuristic, exact and approximate methods, exploration
and exploitation.

Decisions recorded: D-001 minimisation convention, D-002 evaluations as the cost
measure, D-003 no single-run claims, D-004 mechanism over metaphor, D-005
English documentation, D-006 Python 3.14 with uv and a numpy-only core.

## Next, Phase 1 on optimisation

1. Theory notes on the search space, the objective function, local and global
   optima, and the fitness landscape.
2. Then the first implementations, in this order: `benchmarks/sphere.py` as the
   first concrete `Problem`, since it is unimodal with a known optimum of
   $f(0) = 0$, followed by `algorithms/hill_climbing.py` as the first
   `Optimizer`.
3. Then the first experiment: hill climbing on Sphere over 30 seeds with a fixed
   evaluation budget, reporting median, IQR, best and worst along with the
   convergence history, written up in `EXPERIMENTS.md`.

Hill climbing goes first because of how it fails. On a landscape with many local
optima it gets stuck, which makes it the baseline Phases 2 and 3 have to beat,
and it turns the local optimum problem into something measured rather than
asserted.

## Open questions

Carried over from the Phase 0 notes, with the phase where each gets settled:

- Report evaluations or runtime as the primary cost? Phase 4.
- Is TWU a heuristic or an exact pruning bound? Phase 6.
- Where is the line between a variant and a new algorithm? Phase 5.
- Which diversity measure suits binary chromosomes, Hamming distance or
  per-position entropy? Phase 2.
- Which exact miner gives ground truth, Two-Phase or EFIM? Phase 6.
- What budget makes an exact miner and a metaheuristic comparable? Phase 6.
