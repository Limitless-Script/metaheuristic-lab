# EXPERIMENTS

Every experiment records the problem, the algorithm, the parameters, the random
seed, the number of iterations, the population or swarm size, the objective
value, the runtime and the number of evaluations, as listed in AGENTS.md.

Everything below can be reproduced from the command shown with it. The base seed
generates all the per-run seeds through `core.seed.seed_sequence`, so a single
integer reproduces a whole table.

---

## E-001, hill climbing on Sphere and on Rastrigin

Date: 2026-08-21. Phase: 1. Branch: `phase-1-optimization`.

**Question.** Does the baseline behave the way `docs/theory/13-hill-climbing.md`
predicts, solving the landscape with one minimum and getting stuck at a
seed-dependent local minimum on the landscape with many?

The prediction was written down before the run. First, Sphere should converge
near zero with little variation between seeds. Second, Rastrigin should stall
well above zero, and the results should vary a lot between seeds, because each
random start lands in a different valley.

| Field | Value |
| --- | --- |
| Problems | Sphere (one minimum) and Rastrigin (many), both on $[-5.12, 5.12]^d$ |
| Dimensions | 2, 10, 30 |
| Algorithm | `hill_climbing`, stochastic (1+1), Gaussian step, clipped to the box |
| Parameters | `step_size=0.1`, `max_evaluations=10000` |
| Base seed | 2024 |
| Runs | 30 per cell |
| Evaluation budget | 10,000 per run, the same everywhere |
| Iterations | 9,999 proposals per run |
| Population size | 1, since this is a trajectory method |

```bash
uv run mhlab run --problem sphere --dimension 10 --runs 30 --seed 2024 \
  --step-size 0.1 --budget 10000
```

**Results.** Fitness over 30 runs, lower is better, and the known optimum is 0
for both functions.

| $d$ | Problem | Best | Median | IQR | Worst | Mean ± std | Acceptance | Mean runtime (s) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | Sphere | 8.29e-08 | 1.01e-06 | 1.09e-06 | 5.18e-06 | 1.38e-06 ± 1.16e-06 | 0.0053 | 0.0333 |
| 2 | Rastrigin | 0.995 | 14.92 | 14.92 | 49.75 | 15.89 ± 12.50 | 0.0013 | 0.0524 |
| 10 | Sphere | 5.38e-03 | 8.63e-03 | 2.79e-03 | 1.26e-02 | 8.86e-03 ± 2.08e-03 | 0.0131 | 0.0385 |
| 10 | Rastrigin | 41.70 | 91.53 | 31.45 | 137.27 | 88.92 ± 20.98 | 0.0022 | 0.0552 |
| 30 | Sphere | 0.113 | 0.158 | 0.031 | 0.198 | 0.161 ± 0.020 | 0.0233 | 0.0393 |
| 30 | Rastrigin | 209.16 | 290.45 | 33.94 | 344.67 | 283.27 ± 34.57 | 0.0033 | 0.0573 |

**Observations.**

1. Both predictions held. At $d = 2$ Sphere reaches about $10^{-6}$, six orders
   of magnitude better than Rastrigin's 14.9, with the same budget, the same
   parameters and the same seeds. The only difference between the two rows is
   how many minima the function has.

2. The finding is in the spread rather than the median. At $d = 2$ Rastrigin's
   IQR (14.92) is as large as its median (14.92), and the best run (0.995) is 50
   times better than the worst (49.75). What the method returns is a sample from
   the distribution of local minima, not an estimate of the optimum.

   Writing "hill climbing achieves 0.995 on Rastrigin", meaning the best of 30
   runs, would be a true sentence that misrepresents the method by a factor of
   15. This is D-003, observed rather than argued.

3. Rastrigin's best result at $d = 2$ is 0.995, which is very close to 1.0, the
   value at the lattice points $(\pm 1, 0)$ and $(0, \pm 1)$. Those are the first
   ring of local minima around the origin. Not one run in 30 reached the origin
   itself. The climber lands in a valley and stays in it.

4. Both problems degrade sharply with dimension. Sphere goes from $10^{-6}$ to
   $10^{-2}$ to $10^{-1}$, so a fixed budget of 10,000 evaluations no longer
   converges it at $d = 30$. Any comparison that quotes a Sphere number has to
   state the dimension and the budget alongside it.

5. Acceptance rates are very low, between 0.1% and 2.3%, and they rise with
   dimension. The low absolute value says $\sigma = 0.1$ is far too large once
   the search is near a minimum, so almost every proposal is rejected and most of
   the budget buys nothing. This was not predicted, and it is what prompted
   E-002.

**Conclusion.** Scoped to these two problems, these three dimensions, a budget of
10,000 evaluations and $\sigma = 0.1$: hill climbing solves the landscape with
one minimum and fails on the landscape with many, and its failure takes the
specific form of seed-dependent variance rather than uniform mediocrity. This is
the baseline Phases 2 and 3 have to beat, and what they need to supply is a way
out of a valley, not faster refinement inside one.

---

## E-002, sweeping the step size

Date: 2026-08-21. Phase: 1. Branch: `phase-1-optimization`.

**Question.** The acceptance rates in E-001 suggested $\sigma = 0.1$ was a poor
choice. This sweep settles the open question left in
`docs/theory/13-hill-climbing.md`: which step size is the fair baseline?

| Field | Value |
| --- | --- |
| Problems | Sphere and Rastrigin |
| Dimension | 10 |
| Algorithm | `hill_climbing` |
| Parameters | `step_size` in {0.01, 0.05, 0.1, 0.5, 1.0, 1.5, 2.0, 3.0}, `max_evaluations=10000` |
| Base seed | 2024 |
| Runs | 30 per cell |

**Results.** Median fitness over 30 runs.

| $\sigma$ | Sphere median | Sphere acceptance | Rastrigin median | Rastrigin IQR | Rastrigin acceptance |
| --- | --- | --- | --- | --- | --- |
| 0.01 | 1.15e-04 | 0.1181 | 89.56 | 36.56 | 0.0153 |
| 0.05 | 2.64e-03 | 0.0248 | 90.09 | 36.46 | 0.0038 |
| 0.10 | 8.63e-03 | 0.0131 | 91.53 | 31.45 | 0.0022 |
| 0.50 | 0.228 | 0.0033 | 47.36 | 22.58 | 0.0017 |
| 1.00 | 0.960 | 0.0020 | 42.92 | 13.78 | 0.0014 |
| 1.50 | 2.055 | 0.0015 | 46.74 | 12.57 | 0.0013 |
| 2.00 | 3.775 | 0.0013 | 54.89 | 6.09 | 0.0012 |
| 3.00 | 8.859 | 0.0010 | 71.06 | 12.52 | 0.0011 |

**Observations.**

1. The two problems want opposite step sizes. Sphere is monotone: the smaller
   $\sigma$ is, the better the result, across the whole range from 0.01 to 3.0.
   Rastrigin is U-shaped, with a minimum around $\sigma = 1.0$ where it is 2.1
   times better than at $\sigma = 0.01$.

2. That is the exploration and exploitation trade-off with numbers attached. On
   a landscape with a single minimum there is nothing to explore, so any budget
   spent exploring is wasted and pure exploitation wins. On a landscape with many
   minima, a large step is a crude escape mechanism: Rastrigin's local minima sit
   about one unit apart, so steps of about that size can occasionally cross a
   ridge instead of being trapped. `04-exploration-vs-exploitation.md` predicts
   this shape, and here it has values.

3. Rastrigin's IQR falls steadily as $\sigma$ grows, from 36.6 down to about 6,
   and it keeps falling past the point where the median starts getting worse.
   Larger steps wash out the dependence on the starting valley, so the run
   becomes less of a lottery and more uniformly mediocre. Consistency and quality
   are separate axes, and reporting only the median would hide the trade between
   them.

4. Acceptance rate falls with $\sigma$ on both problems, so it tracks the step
   size rather than the health of the search, and it cannot by itself say which
   failure mode is happening. It is usable as a control signal for Rechenberg's
   1/5th rule in Phase 5, but not as a measure of quality.

5. No single $\sigma$ is good on both. The best Rastrigin setting, 1.0, is the
   fourth worst for Sphere, six orders of magnitude behind the best. That is No
   Free Lunch appearing inside a single parameter of a single algorithm.

**Conclusion.** Scoped to $d = 10$ and a budget of 10,000 evaluations: there is
no fair single value, so the lab declares $\sigma = 0.1$ as the baseline (D-009)
and reports this sweep next to it. Point 5 also sharpens what Phase 5's adaptive
step size will have to prove. Beating a badly chosen fixed $\sigma$ proves
nothing. It has to beat the best fixed $\sigma$ found by sweeping, which is a
harder and more honest target.

---

## Template

```
## E-00N, <title>

Date: YYYY-MM-DD. Phase: N. Branch: <branch>

**Question.** <what this run is meant to settle, written before the run>

| Field | Value |
| --- | --- |
| Problem | |
| Dimension | |
| Algorithm | |
| Parameters | |
| Base seed | |
| Runs | |
| Evaluation budget | |
| Iterations | |
| Population size | |

**Results** (over N runs)

| Metric | Best | Median | IQR | Worst | Mean runtime (s) |
| --- | --- | --- | --- | --- | --- |
| Fitness | | | | | |

**Observations.**

**Conclusion.** Scoped to this problem, this dimension and this budget, per D-003.
```
