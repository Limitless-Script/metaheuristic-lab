# Exact and approximate methods

Phase 0, foundations.

## The trade

Every optimisation method gives up one of three things: finding the optimum,
finding it reliably, or finishing quickly. Exact methods keep the first two and
pay in runtime. Approximate methods keep the runtime and pay in the other two.

| | Exact | Approximation algorithm | Heuristic or metaheuristic |
| --- | --- | --- | --- |
| Returns the optimum | always | no | no |
| Error bound | zero | proven, e.g. $\le \rho \cdot f(s^*)$ | none |
| Runtime | exponential in the worst case | polynomial | polynomial, you choose when to stop |
| What must be proved | correctness | correctness and the ratio | nothing |
| Kind of evidence | mathematical | mathematical | empirical |

The middle column is what "approximate" means formally. The right column is
where this lab spends most of its time, and the difference between those two
columns is the one most often blurred when people describe their results.

## Exact methods

Exhaustive enumeration evaluates all of $S$. Correct, and useless beyond tiny
inputs, for the reasons in `00-algorithm.md`.

Branch and bound splits $S$ into subsets, computes a bound on the best value
achievable inside each one, and discards a subset as soon as its bound is worse
than the best solution already found. It is still exponential in the worst case,
but in practice it can discard enormous parts of the space. Everything depends
on how tight the bound is.

Dynamic programming applies when a problem has optimal substructure and
overlapping subproblems. It solves 0/1 knapsack in $O(nW)$, which is
pseudo-polynomial: $W$ is a capacity value, not the length of the input.

Constraint and integer programming let you declare the model and hand it to a
solver such as CP-SAT, Gurobi or CPLEX, which applies the machinery above for
you. For moderate instances this is often the right answer, and it is a strong
baseline that metaheuristic papers report less often than they should.

For this lab, exact methods have one job: ground truth. On small instances where
the true optimum is computable, "the GA found 41.7" becomes "the GA found 41.7
against an optimum of 42.0, a gap of 0.7%". Without ground truth you can only
compare algorithms against each other.

## Approximation algorithms

An algorithm is a $\rho$-approximation for a minimisation problem if on every
instance it returns some $s$ with

$$f(s) \le \rho \cdot f(s^*), \qquad \rho \ge 1.$$

The ratio $\rho$ is proven for the worst case over all instances. Greedy
matching gives a 2-approximation for vertex cover. Christofides gives 3/2 for
metric TSP. Greedy set cover gives $\ln n$, and that is tight unless P = NP.

A PTAS achieves $\rho = 1 + \varepsilon$ for any $\varepsilon > 0$, with runtime
polynomial in $n$ once $\varepsilon$ is fixed. An FPTAS is also polynomial in
$1/\varepsilon$, and 0/1 knapsack has one. Some problems admit nothing at all:
general TSP has no constant-factor approximation unless P = NP, since one would
solve Hamiltonian cycle.

## Where metaheuristics sit

Metaheuristics are approximate, but they are not approximation algorithms,
because they carry no proven ratio. A GA might land within 0.1% of the optimum
on one instance and 40% away on another, and without ground truth there is no
way to tell which one happened.

This is the methodological centre of the lab, and it is why AGENTS.md principle
4 exists. With no theoretical guarantee, the only evidence available is
statistical, which in practice means four things:

- several independent runs, with the seeds recorded (`core.seed.seed_sequence`);
- a fixed evaluation budget, shared by every algorithm being compared;
- reporting the whole distribution, so median, IQR, best and worst, rather than
  only the best run;
- a significance test before claiming one algorithm beats another (Phase 4).

Reporting the best of 30 runs as though it were the result is the standard
failure of this literature. The best of 30 stochastic runs is a sample maximum,
not an estimate of what the method does.

## Choosing between the columns

Use an exact method when the instance is small, when the problem has structure
you can exploit (dynamic programming, network flow, matroids), when optimality
is contractually required, or when you need ground truth to calibrate something
else.

Use an approximation algorithm when you need a proven bound and one exists for
your problem.

Use a metaheuristic when the instance is large, when the objective is a black
box or noisy or non-differentiable, when the constraints are awkward, when a
good answer soon beats a perfect answer eventually, or when no exact formulation
is practical.

High-utility itemset mining, from Phase 6 onward, is the last case. Its search
space is $2^n$ in the number of items. Exact miners exist (Two-Phase, HUI-Miner,
EFIM) and are strong on moderate datasets, and the argument for metaheuristics
rests on large dense datasets where exact miners run out of memory. That framing
matters: metaheuristics are being offered as an answer to scale, not to
correctness. Phase 9 is where that claim gets tested.

## What this means for the lab

"Approximate" covers two different things. An approximation algorithm trades the
optimum for a proven bound. A metaheuristic trades it for empirical evidence and
nothing else. Since this lab lives in the second category, its conclusions are
worth exactly as much as its experimental method.

## References

- Vazirani, V. *Approximation Algorithms* (2001).
- Williamson, D., Shmoys, D. *The Design of Approximation Algorithms* (2011).
- Land, A. H., Doig, A. G. "An Automatic Method of Solving Discrete Programming Problems", *Econometrica* 28(3), 1960.
- Fournier-Viger, P. et al. "A Survey of High Utility Itemset Mining" (2019).

## Open questions

- Which exact miner should provide ground truth in Phase 6, Two-Phase (simple
  but slow) or EFIM (fast but more work to implement)? Decide before Phase 7.
- What evaluation budget makes a fair comparison between an exact miner, which
  runs to completion, and a metaheuristic, which runs until you stop it?
