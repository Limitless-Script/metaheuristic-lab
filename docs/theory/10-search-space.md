# Search space

Phase 1, optimisation.

## What it is

The search space $S$ is the set of candidate solutions an algorithm is allowed
to consider. Two independent choices fix it: how a solution is encoded, and
which encodings count as feasible. Neither comes with the problem. Both are
design decisions, and together they shape the algorithm's behaviour more than
the choice of algorithm does.

## Representation

The same problem can be encoded in several ways, and each one gives a different
$S$:

| Problem | Representation | $S$ | Size |
| --- | --- | --- | --- |
| Minimising a continuous function | real vector | $\prod_i [l_i, u_i] \subset \mathbb{R}^d$ | uncountable |
| Choosing a subset | binary string | $\{0,1\}^n$ | $2^n$ |
| Travelling salesman | permutation | orderings of $n$ cities | $n!$, or $(n-1)!/2$ up to symmetry |
| Scheduling | assignment vector | machine per job | $\vert M \vert^{\vert J \vert}$ |
| High-utility itemsets | binary itemset vector | $\{0,1\}^n$ minus the empty set | $2^n - 1$ |

The `Problem` class in this lab fixes the first row: a real vector of length
`dimension`, confined to a box by `lower` and `upper`. Phases 7 and 8 will need
the binary encoding in the last row, so the class will have to widen. That is a
scheduled cost rather than an oversight, and it is one of the open questions
below.

The representation decides which operators are even definable. One-point
crossover makes sense on a binary string and destroys a permutation, because it
produces tours that visit some cities twice and others not at all. Gaussian
mutation makes sense on a real vector and has no meaning on a permutation.
Choosing the encoding chooses the vocabulary of moves available.

## Search space against solution space

The solution space is what the problem is about: all the itemsets that exist.
The search space is what the encoding lets the algorithm reach. When they differ,
something is wrong, and there are three common ways that happens.

Infeasible encodings. Using $\{0,1\}^n$ for knapsack means some strings describe
selections that are over the weight limit. You can reject them and waste the
evaluation, repair them back to feasibility and bias the sampling distribution,
or penalise them in the objective and soften the boundary. All three change the
landscape.

Redundancy. Several encodings describe the same solution. A permutation-encoded
tour has $2n$ representations once you account for rotation and reflection, so
the search spends effort distinguishing solutions that are identical.

Unreachable solutions. The encoding cannot express part of the solution space at
all, which silently caps how good the answer can get. This is the hardest of the
three to notice, because the results look fine.

## Bounds and the box

For continuous problems this lab uses box constraints: each variable $x_i$ stays
in $[l_i, u_i]$. `Problem.lower` and `Problem.upper` hold those arrays.

Box constraints are the mildest constraint there is, and they still force a
decision every time an operator proposes a point outside the box:

| Strategy | Effect |
| --- | --- |
| Clip to the boundary | simple, but piles up probability on the faces of the box |
| Reflect back inside | keeps the step length, can oscillate in a corner |
| Reject and resample | unbiased in the interior, wastes evaluations near the edge |
| Wrap around | removes the boundary entirely, and connects unrelated regions |

None of them is neutral. On Sphere the optimum sits at the centre, so the choice
barely shows up in the results. On a problem whose optimum sits on a boundary,
clipping helps and rejection hurts. This lab clips (D-008) and records the choice
so results stay interpretable.

## Dimensionality

$|S|$ grows exponentially with the number of variables $d$, and three separate
effects come out of that. Together they are called the curse of dimensionality.

Volume moves to the boundary. In a $d$-dimensional cube, the fraction of the
volume that lies within the middle 90% of every axis is $0.9^d$. At $d = 10$
that is 35%, and at $d = 100$ it is 0.0027%. Almost every point you sample
uniformly is near some face.

Distances stop being informative. As $d$ grows, the ratio between the nearest and
the farthest point in a random sample approaches 1, so "nearby" loses its
meaning and any search guided by distance loses its signal.

Sampling gets hopeless. Covering $[0,1]^d$ at a resolution of 0.1 takes $10^d$
points.

This is why a benchmark result has to state its dimension. "PSO beats GA on
Rastrigin" is not a claim. "At $d = 30$ with a budget of 10,000 evaluations" is.

## Neighbourhood

For local search, the space alone is not enough. It also needs a notion of which
solutions are close together. That is what a neighbourhood function
$N : S \to 2^S$ gives: the set of solutions reachable in a single move. Flipping
one bit gives $|N(s)| = n$ on binary strings, 2-opt gives $\binom{n}{2}$ on
tours, and for real vectors a ball $\{x' : \lVert x' - x \rVert \le \sigma\}$ is
continuous, so it gets sampled rather than listed.

The neighbourhood, not the space, is what makes a solution a local optimum. That
is the subject of `12-local-and-global-optima.md`, and it is the most useful idea
in this phase.

## What this means for the lab

$S$ is chosen, not discovered. Before implementing any optimizer, three things
need pinning down and writing into the record: the encoding, the
constraint-handling strategy and the neighbourhood. In this lab they are a real
vector, clipping to the box, and a Gaussian ball of radius $\sigma$.

## References

- Rothlauf, F. *Representations for Genetic and Evolutionary Algorithms* (2006).
- Talbi, E-G. *Metaheuristics: From Design to Implementation* (2009), ch. 1.
- Beyer, H-G., Schwefel, H-P. "Evolution Strategies, A Comprehensive Introduction", *Natural Computing* 1, 2002.

## Open questions

- When binary encodings arrive in Phase 7, does `Problem` become generic over the
  encoding type, or does a second base class appear next to it?
