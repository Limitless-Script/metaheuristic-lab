# Heuristic

Phase 0, foundations.

## What a heuristic is

A heuristic is a rule that gives up the guarantee of finding the best answer in
exchange for finishing in reasonable time. It uses knowledge about the problem
to decide where to look next, and it accepts that the answer may be suboptimal,
usually without any way to say by how much.

The word comes from the Greek *heuriskein*, to find. Polya used it for problem
solving in *How to Solve It* (1945). Simon's idea of bounded rationality (1955)
gives the economic version: an agent with limited time and information
*satisfices*, taking a good enough answer instead of searching for the best one.

## What gets given up

| Property | Exact algorithm | Heuristic |
| --- | --- | --- |
| Finds the optimum | yes | not guaranteed |
| Error bound | zero | usually unknown |
| Runtime | often exponential | usually polynomial |
| Completeness | finds a solution if one exists | may miss it |

An approximation algorithm sits between the two. It is a heuristic that comes
with a proven bound on how bad its answer can be, which is covered in
`03-exact-vs-approximate.md`. Most heuristics in practical use have no such
proof, and the case for them is empirical.

## Three kinds of heuristic

**Constructive heuristics** build a solution one piece at a time and never go
back. Greedy methods are the standard example: at each step take whichever piece
scores best right now. Nearest neighbour builds a tour that way, and knapsack
takes items in order of value per unit weight. These are cheap, usually
$O(n \log n)$, and they give you a starting point rather than an answer.

**Improvement heuristics**, also called local search, start from a complete
solution and keep replacing it with a better nearby one. "Nearby" has to be
defined, which is what a neighbourhood $N(s) \subseteq S$ does: the set of
solutions reachable in one move. Flipping one bit of a binary string is a
neighbourhood. Reversing a segment of a tour (2-opt) is another. Local search
stops at a local optimum, a solution $s$ with $f(s) \le f(s')$ for every
$s' \in N(s)$.

**Problem-specific rules** encode domain knowledge directly. In high-utility
itemset mining, the transaction-weighted utilisation bound (TWU) rules out items
that cannot appear in any high-utility itemset. That is closer to exact pruning
than to a heuristic, but the instinct is the same: use structure so you do not
have to look everywhere.

## A worked example, and how it fails

Knapsack: items have value $v_i$ and weight $w_i$, and the sack holds $W$. The
greedy rule takes items in decreasing order of $v_i / w_i$ while they fit. It
costs $O(n \log n)$, dominated by the sort.

For the fractional version, where you can take part of an item, greedy is
provably optimal. For the 0/1 version it can be arbitrarily bad. Take a capacity
of 10 and three items: $A = (v{=}6, w{=}6)$, $B = (v{=}5, w{=}5)$ and
$C = (v{=}5, w{=}5)$. The ratios are 1.0, 1.0 and 1.0, so suppose ties break
toward $A$. Greedy takes $A$, then neither $B$ nor $C$ fits in the remaining 4
units, and it returns 6. The best answer is $B + C$, worth 10.

The general lesson is that a heuristic's failures are structural rather than
random. It fails on instances where the local information misleads it, and on
those instances it fails the same way every single time.

## Why heuristics alone are not enough

A local search stops at the first local optimum it reaches. On a landscape with
many local optima that can be far from the best answer, and running it again
from the same starting point gives the same result. There are two ways forward.

The first is to restart from a different random point. Cheap, but it throws away
everything learned in the previous attempt.

The second is to build in a way of leaving a local optimum: sometimes accept a
worse solution, or keep several solutions instead of one. That second answer is
what turns a heuristic into a metaheuristic (`02-metaheuristic.md`). The step
from one to the other is the step from "improve until stuck" to "have a plan for
being stuck".

## What this means for the lab

Heuristics are where knowledge about the problem enters. In later phases they
show up inside metaheuristics rather than beside them: seeding a GA population
with greedy solutions, running a local search on each offspring in a memetic
algorithm, or pruning with TWU in itemset mining. Phase 5 is exactly this kind
of combination.

## References

- Polya, G. *How to Solve It* (1945).
- Simon, H. A. "A Behavioral Model of Rational Choice", *QJE* 69(1), 1955.
- Pearl, J. *Heuristics: Intelligent Search Strategies* (1984).
- Hoos, H., Stützle, T. *Stochastic Local Search: Foundations and Applications* (2004).

## Open questions

- Is TWU a heuristic or an exact pruning bound? It is an upper bound on utility,
  so pruning with it never discards a real answer, which makes it exact.
  Revisit in Phase 6.
