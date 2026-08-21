# Algorithm

Phase 0, foundations.

## What an algorithm is

An algorithm is a finite, unambiguous procedure that turns an input into an
output. Knuth lists five properties it has to satisfy (TAOCP Vol. 1, section 1.1):

1. Finiteness: it stops after finitely many steps.
2. Definiteness: every step is precisely defined.
3. Input: zero or more inputs from a specified set.
4. Output: one or more outputs, related to the input in a specified way.
5. Effectiveness: every step is simple enough to actually carry out.

The relation in point 4 is the specification. An algorithm is correct when it
produces an output meeting that specification for every valid input, not just
for the inputs someone happened to test.

## The two questions we ask about any algorithm

The first is correctness. The second is complexity: how do time and memory grow
as the input gets bigger?

Complexity is written asymptotically. $O(\cdot)$ is an upper bound,
$\Omega(\cdot)$ a lower bound, $\Theta(\cdot)$ a tight one. The count is of
elementary operations, not seconds, which is what makes it independent of the
machine and the language.

For optimisation the elementary operation that matters is usually one call to
the objective function, not one machine instruction. Two algorithms that use the
same number of objective calls are comparable even if their internal bookkeeping
differs. That is why `OptimizationResult` stores `evaluations` separately from
`runtime_seconds`.

## Optimisation stated as a computational problem

A combinatorial optimisation problem is a triple $(S, f, \text{goal})$:

- $S$ is the search space, the set of feasible solutions;
- $f : S \to \mathbb{R}$ is the objective function;
- the goal is to minimise or maximise $f$ over $S$.

We want $s^* \in S$ with $f(s^*) \le f(s)$ for every $s \in S$. This lab always
minimises, and writes maximisation problems as minimisation by flipping the sign
of $f$. The `Problem` class in `src/metaheuristic_lab/core/problem.py` enforces
that convention.

## Why you cannot just try everything

For discrete problems $|S|$ usually grows exponentially or factorially:

| Problem | Size of the search space |
| --- | --- |
| Choosing a subset of $n$ items | $2^n$ |
| Ordering $n$ cities into a tour | $(n-1)!/2$ |
| Finding high-utility itemsets over $n$ items | $2^n - 1$ |

At $n = 60$ we already have $2^{60} \approx 1.15 \times 10^{18}$ candidates. A
machine checking a billion per second would need about 36 years. At $n = 100$
the count is larger than the number of atoms in the observable universe.

This is the concrete reason the roadmap moves on to heuristics. High-utility
itemset mining searches over subsets of items, and real transaction datasets
have thousands of distinct items. Checking everything there is not slow, it is
impossible.

## Complexity classes, in one paragraph

P is the set of decision problems solvable in polynomial time. NP is the set
whose solutions can be *verified* in polynomial time. NP-hard means at least as
hard as everything in NP, and NP-complete means both in NP and NP-hard.
Optimisation problems are usually NP-hard rather than NP-complete, because they
ask for the best solution instead of answering yes or no. The travelling
salesman problem, knapsack, set cover and graph colouring are the usual
examples.

NP-hard does not mean unsolvable. It means nobody knows an algorithm that solves
every instance optimally in polynomial time, and finding one would settle P
versus NP. Particular instances can still be easy.

## What this means for the lab

An algorithm offers a guarantee: correct output at a bounded cost. For NP-hard
optimisation, keeping that guarantee forces an exponential cost. Every later
phase of this roadmap is about choosing which part of the guarantee to give up
and measuring what you get back.

## References

- Knuth, D. E. *The Art of Computer Programming*, Vol. 1, section 1.1.
- Cormen, Leiserson, Rivest, Stein. *Introduction to Algorithms*, 4th ed., ch. 1 to 3 and 34.
- Garey, M. R., Johnson, D. S. *Computers and Intractability* (1979).

## Open questions

- Which cost should the lab report first, objective evaluations or wall-clock
  runtime? Evaluations do not depend on the machine, but runtime is what a user
  actually waits for. Revisit in Phase 4.
