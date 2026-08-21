# STATE

Last updated: 2026-08-21.

## Where the project is

Phase 1, optimisation. Finished: the theory is written up, the baseline is
implemented, and two experiments have been run and recorded.

## Done

### Project setup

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

`make check` passes, and `mhlab run` executes an experiment from the terminal.

### Phase 0, foundations, theory only

Notes in `docs/theory/`, indexed by its README: algorithm, heuristic,
metaheuristic, exact and approximate methods, exploration and exploitation.

Decisions: D-001 minimisation convention, D-002 evaluations as the cost measure,
D-003 no single-run claims, D-004 mechanism over metaphor, D-005 English
documentation, D-006 Python 3.14 with uv and a numpy-only core.

### Phase 1, optimisation

Theory notes:

- `10-search-space.md` on representation, constraints, box handling, the curse
  of dimensionality and the neighbourhood.
- `11-objective-function.md` on what $f$ has to provide, which properties decide
  difficulty, evaluation cost, and the fitness landscape.
- `12-local-and-global-optima.md` on why a local optimum belongs to $(S, f, N)$
  rather than to $f$, and on basins of attraction.
- `13-hill-climbing.md` on the baseline, its variants, the step size as the
  exploration and exploitation dial, and a written-down prediction of how it
  fails.

Implementation:

- `core.problem.Problem` became a base class that stores the name, dimension and
  bounds, so a benchmark only supplies `evaluate`. It also provides
  `random_point` and `clip`.
- `core.result.OptimizationResult` gained a `metrics` field, so diagnostics
  measured during a run stay separate from the parameters set before it.
- `benchmarks/` holds `Sphere` for checking that an optimizer works and
  `Rastrigin` for showing what many local minima do, plus a `get_benchmark`
  lookup.
- `algorithms/hill_climbing.py` is a stochastic (1+1) hill climber with a fixed
  Gaussian step, clipping, acceptance of ties, and an acceptance-rate metric.
- `experiments/runner.py` runs an optimizer once per seed and summarises the
  spread with best, median, IQR, worst, mean, standard deviation and runtime.
- `mhlab run --problem ... --dimension ... --runs ... --seed ...`.
- 43 tests passing, mypy clean over `src`.

Experiments, written up in `EXPERIMENTS.md`:

- E-001 ran both problems at $d$ of 2, 10 and 30, over 30 seeds with 10,000
  evaluations each. Both written-down predictions held. At $d = 2$ Sphere reaches
  about 1.0e-06 while Rastrigin stalls at a median of 14.9 with an IQR of 14.9,
  and that spread across seeds is the local minimum problem in measurable form.
  Reporting the best of 30 on Rastrigin (0.995) would have overstated the method
  by a factor of 15.
- E-002 swept the step size at $d = 10$. Sphere is monotone, preferring the
  smallest step tested. Rastrigin is U-shaped with a minimum near $\sigma = 1.0$,
  2.1 times better than at 0.01, because steps of about that size can cross
  between valleys. The exploration and exploitation trade-off with numbers
  attached, and No Free Lunch inside one parameter.

Decisions: D-007 Rastrigin implemented early with a justification, D-008 clipping
for box constraints, D-009 a fixed step size of 0.1 as the baseline with the
sweep published beside it.

## Next, Phase 2 on genetic algorithms

1. Theory notes on representation, population, fitness, selection (roulette,
   tournament, rank), crossover (one-point, uniform, blend), mutation, elitism,
   and how diversity collapses.
2. Implementation of `algorithms/genetic_algorithm.py` against the same
   `Optimizer` interface, so its results line up with E-001's tables directly.
3. Experiment E-003: the GA against the hill-climbing baseline on Sphere and
   Rastrigin at $d$ of 2, 10 and 30, with the same 10,000-evaluation budget and
   the same 30 seeds. The equal-budget rule from D-002 is what makes that
   comparison mean anything.

The question Phase 2 has to answer is whether a population plus recombination
actually provides the escape from a valley that E-001 showed hill climbing
lacks, or whether it only refines faster. E-002 sets the bar: a GA that only
beats $\sigma = 0.1$ has beaten a deliberately unfavourable setting rather than
the baseline.

## Open questions

Carried forward, with the phase where each gets settled:

- Report evaluations or runtime as the primary cost? Phase 4.
- Should fitness-distance correlation be recorded per benchmark, so results can
  be explained rather than only reported? Phase 4.
- Measure Rastrigin's basin structure directly, by counting distinct local minima
  over many restarts? Phase 2, since it would say how multimodal the instrument
  really is.
- Which diversity measure suits binary chromosomes, Hamming distance or
  per-position entropy? Phase 2.
- Where is the line between a variant and a new algorithm? Phase 5.
- Does `Problem` become generic over the encoding, or does a second base class
  appear beside it, when binary encodings arrive? Phase 7.
- Is TWU a heuristic or an exact pruning bound? Phase 6.
- Which exact miner gives ground truth, Two-Phase or EFIM? Phase 6.
- What budget makes an exact miner and a metaheuristic comparable? Phase 6.
