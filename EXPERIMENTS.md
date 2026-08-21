# EXPERIMENTS

Every experiment records the problem, the algorithm, the parameters, the random
seed, the number of iterations, the population or swarm size, the objective
value, the runtime and the number of evaluations, as listed in AGENTS.md.

Nothing has been run yet. Phase 0 is theory only, and no algorithm is
implemented. The first entry will be hill climbing on Sphere in Phase 1.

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
