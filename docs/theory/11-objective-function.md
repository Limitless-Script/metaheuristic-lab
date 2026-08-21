# Objective function

Phase 1, optimisation.

## What it is

The objective function $f : S \to \mathbb{R}$ scores a candidate solution, and
the problem is

$$\min_{x \in S} f(x)$$

by the convention in D-001. Maximisation is written as $\min -f$.

Different communities use different words. Optimisation says objective, cost or
loss; evolutionary computation says fitness; simulated annealing says energy.
"Fitness" usually implies maximisation, which is one more reason the lab fixes a
single direction and flips the sign at the boundary instead of carrying a goal
flag through every operator.

## What $f$ has to provide

Only one thing: a total order on candidates. Given $x$ and $y$, the algorithm
must be able to say which one it prefers.

It does not need a gradient, continuity, a closed form, or even determinism. A
metaheuristic treats $f$ as a black box, which might be a simulation, a physical
experiment or a scan over a database. That is the whole reason metaheuristics
get used: when a gradient exists and the landscape is well behaved, gradient
methods are far better.

Properties $f$ may or may not have still matter enormously:

| Property | Why it matters |
| --- | --- |
| Modality | one minimum or many, which decides whether escape mechanisms are needed |
| Separability | if $f(x) = \sum_i g_i(x_i)$ you can optimise one coordinate at a time |
| Conditioning | long narrow valleys make progress directions awkward |
| Ruggedness | how much a neighbour's fitness tells you about this one |
| Deceptiveness | improvement points away from the global optimum |
| Noise | $f(x)$ changes between calls, so one call is only an estimate |
| Plateaus | flat regions where the ordering gives no direction at all |

Separability is worth dwelling on, because it is the most common way a benchmark
result flatters an algorithm. Sphere and Rastrigin are both fully separable, so
an algorithm that changes one coordinate at a time gets an advantage there that
will not transfer to a real problem. Rosenbrock is not separable, which is
exactly why it belongs in the Phase 4 suite.

## Evaluation cost is the currency

In a real application one evaluation can take seconds or hours: a finite element
simulation, a backtest, a full pass over a transaction database. Next to that,
the algorithm's own arithmetic is free.

That is the reasoning behind D-002. The lab counts evaluations as the primary
cost and gives every compared algorithm the same budget.
`OptimizationResult.evaluations` is incremented by the optimizer rather than
inferred from the iteration count, because a generational GA with a population of
50 running for 100 generations spends 5,000 evaluations, not 100.

Two standard ways to reduce that cost, noted here and left for later phases.
Caching repeated evaluations is sound when $f$ is deterministic, though the
budget accounting has to say so, since a cache hit is not an evaluation. Surrogate
models fit a cheap approximation of $f$, search that instead, and verify only the
promising points against the real thing.

## Constraints

There are three ways to fold constraints into $f$.

A penalty adds a term: $f'(x) = f(x) + \lambda \cdot \text{violation}(x)$. It is
simple, and the behaviour depends entirely on $\lambda$. Too small and
infeasible solutions win; too large and the boundary becomes a wall the search
cannot travel along.

Repair maps infeasible points back to feasible ones. Every evaluation stays
useful, at the cost of a biased sampling distribution.

Feasibility-preserving operators are moves that cannot leave $S$ in the first
place. Best when you can design them, and hardest to design.

Phase 1 has only box constraints, handled by clipping, which is the simplest
form of repair.

## Fitness landscape

The triple $(S, N, f)$ of space, neighbourhood and objective is the fitness
landscape. The picture of hills and valleys only makes sense once $N$ is fixed,
because without a neighbourhood there is no such thing as "nearby" and therefore
no landscape. This is worth saying explicitly, since the landscape metaphor is
usually introduced as if it were a property of $f$ by itself.

Two landscape properties can actually be measured, and they are useful later for
explaining results rather than just reporting them.

Fitness-distance correlation is the correlation between $f(x)$ and the distance
from $x$ to the global optimum. Near $+1$ the landscape guides a minimiser
toward the answer, near $0$ it gives no guidance, and negative means it actively
misleads. Computing it requires knowing the optimum, so it works on benchmarks
and not on real problems.

Random-walk autocorrelation measures how quickly fitness decorrelates as you
walk randomly through the space. High autocorrelation means a smooth landscape
where local search works, and low means a rugged one where it does not.

## Sphere, concretely

$$f(x) = \sum_{i=1}^{d} x_i^2, \qquad x \in [-5.12, 5.12]^d$$

with its minimum at $f(0) = 0$. It has one minimum, it is convex, separable,
perfectly conditioned, smooth and noiseless. Every property points the easy way.

That makes Sphere useless for telling algorithms apart and ideal for checking
that an implementation works. An optimizer that cannot solve Sphere has a bug,
not a weakness. It is the first benchmark in the lab for that reason alone.

## What this means for the lab

$f$ defines the problem, and $(S, N, f)$ defines how hard it is. A result
reported without the properties of $f$, meaning its modality, separability,
conditioning and dimension, cannot be interpreted, because there is no way to
know what the algorithm's success was evidence of.

## References

- Jones, T., Forrest, S. "Fitness Distance Correlation as a Measure of Problem Difficulty", *ICGA*, 1995.
- Weinberger, E. "Correlated and Uncorrelated Fitness Landscapes", *Biological Cybernetics* 63, 1990.
- Hansen, N. et al. "Real-Parameter Black-Box Optimization Benchmarking" (BBOB, 2009).
- Coello Coello, C. "Theoretical and Numerical Constraint-Handling Techniques", *CMAME* 191, 2002.

## Open questions

- Should the lab record fitness-distance correlation for each benchmark? It is
  cheap to compute on synthetic functions with known optima, and it would let
  Phase 4 explain why an algorithm won rather than only reporting that it did.
