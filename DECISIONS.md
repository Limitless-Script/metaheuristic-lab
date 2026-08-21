# DECISIONS

Decisions about method and architecture, oldest first. Each one says what was
decided, why, and what would make us change our minds.

---

## D-001, all problems are written as minimisation

Date: 2026-08-21. Phase: 0. Status: accepted.

Every `Problem` in the lab minimises its objective. Problems that are naturally
maximisation, such as itemset utility or fitness, are written as minimisation by
flipping the sign of $f$.

Why: optimizers need to be interchangeable between experiments. A per-problem
"goal" flag would put a branch inside every selection, comparison and elitism
step, and one missed branch silently inverts a result.

We would change this if a problem appeared where flipping the sign is
numerically unsafe, for instance where the negated range breaks a bound
calculation.

---

## D-002, cost is counted in objective evaluations as well as seconds

Date: 2026-08-21. Phase: 0. Status: accepted.

`OptimizationResult` stores `evaluations` and `runtime_seconds` separately, and
comparisons give every algorithm the same evaluation budget.

Why: the number of evaluations does not depend on the machine, the language or
how tidy the implementation is, so it compares algorithms rather than code.
Runtime still gets recorded because it is what a user waits for, and because
GA and PSO differ in how much bookkeeping they do per evaluation.

We would change this if a method under comparison had negligible evaluation cost
but dominant bookkeeping cost, which would make an equal-evaluation budget
unfair to the others.

---

## D-003, no claim of superiority from a single run

Date: 2026-08-21. Phase: 0. Status: accepted.

Comparisons need several independent seeds (`core.seed.seed_sequence`), a report
of the whole distribution (median, IQR, best, worst) and a significance test.
The best of $n$ runs is never presented as "the result".

Why: metaheuristics carry no proven approximation ratio
(`docs/theory/03-exact-vs-approximate.md`), so the experimental method is the
only evidence there is. The best of 30 stochastic runs is a sample maximum, not
an estimate of what the method does.

This never changes for comparisons. Single runs are still fine for smoke tests
and debugging, which are not claims.

---

## D-004, algorithms are judged on mechanism and evidence, not metaphor

Date: 2026-08-21. Phase: 0. Status: accepted.

Nature-inspired framing is used for intuition only. An algorithm enters the lab
because its mechanism differs from what is already implemented, not because it
has a new metaphor.

Why: Sörensen (2015) documents a large literature of algorithms that are novel
in metaphor and identical in mechanism. Admitting them would grow the comparison
matrix without adding information.

We would change this if a metaphor-derived method turned out to have a mechanism
that does not reduce to one already covered.

---

## D-005, documentation is written in English

Date: 2026-08-21. Phase: 0. Status: accepted.

Theory notes, code, commit messages and repository documents are in English.

Why: the reference literature and the identifiers in the code are in English, so
mixing languages inside a note would split the terminology.

We would change this if the main audience for the repository changed.

---

## D-006, Python 3.14 with uv, and numpy as the only runtime dependency

Date: 2026-08-21. Phase: 0. Status: accepted.

Plotting and statistics (matplotlib, pandas, scipy) sit behind the optional
`analysis` extra rather than in the main dependency list.

Why: AGENTS.md asks for implementations that stay light on dependencies. If the
core package imports cleanly with only numpy, then algorithm code cannot quietly
start depending on a plotting or statistics library, which keeps implementation
separate from analysis (AGENTS.md principle 6).

We would change this if a core algorithm needed a numerical routine that would
be error-prone to reimplement from scipy.
