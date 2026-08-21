# Local and global optima

Phase 1, optimisation.

## Definitions

Take a landscape $(S, N, f)$ and remember that we always minimise.

A global optimum is a point $x^* \in S$ with $f(x^*) \le f(x)$ for every
$x \in S$. It depends only on $S$ and $f$. There can be several points with the
same best value, so the optimal value is unique but the optimiser need not be.

A local optimum is a point $\hat{x}$ with $f(\hat{x}) \le f(x)$ for every
$x \in N(\hat{x})$. It depends on $S$, on $f$, and on $N$. Every global optimum
is also a local optimum, but not the other way round, and the gap between the two
is what every metaheuristic exists to close.

The strict versions replace $\le$ with $<$ for $x \ne \hat{x}$. The non-strict
version includes plateaus, which are connected regions of equal fitness. A
search that only accepts strict improvement stalls on them, which is why the
hill climber in this lab accepts ties.

## The neighbourhood is what creates the local optimum

This is the idea worth taking away from Phase 1, so here it is as plainly as
possible: a local optimum is not a feature of the objective function. It is a
feature of the objective function paired with a neighbourhood.

A small example. Let $S = \{0,1\}^4$ and let $f$ count the zeros, to be
minimised. Under 1-bit-flip, the string $0111$ has neighbours $1111$ (better),
$0011$, $0101$, $0110$ (all worse), so it is not a local optimum. Now suppose the
objective were such that every 1-flip from $0111$ made things worse but some
2-flip improved it. Under 1-bit-flip that string is a local optimum. Under
2-bit-flip it is not.

Same space, same objective, different local optima.

Two things follow. Making $N$ bigger removes local optima and costs evaluations,
and in the extreme where $N(x) = S$ the only local optimum is the global one,
which means local search has turned into exhaustive search. The trade-off from
`00-algorithm.md` shows up again one level down. Variable neighbourhood search is
the metaheuristic built directly on this observation: when stuck under $N_1$,
switch to $N_2$, since a local optimum under one neighbourhood is usually not one
under another.

## Basins of attraction

The basin of attraction of a local optimum $\hat{x}$ is the set of starting
points from which a given local search ends up at $\hat{x}$. Basins partition the
space, up to ties, and their relative sizes decide whether restarting is worth
anything:

$$\Pr[\text{a random start finds } x^*] = \frac{|\text{basin}(x^*)|}{|S|}$$

With $r$ independent restarts the chance of success is $1 - (1 - p)^r$, where $p$
is that probability. If $p = 0.1$, then 22 restarts give about a 90% chance, and
a sophisticated metaheuristic may not be worth its complexity. If
$p = 10^{-6}$, restarts are hopeless and the only way forward is something that
carries information between attempts: a population, a memory, a pheromone
matrix.

Working out which regime a problem is in is a legitimate experiment and a cheap
one. Run the local search from many random starts and count how many distinct
local optima you land in, and how good they are.

## Modality

A unimodal landscape has one local optimum, which is therefore the global one.
Sphere is the example. Local search is enough, and the problem tests whether the
implementation is correct rather than whether the algorithm is good.

A multimodal landscape has many. Rastrigin has roughly $10^d$ of them inside its
standard box. Escape mechanisms are mandatory.

A deceptive landscape is worse: following improvement leads away from $x^*$. The
global optimum sits in a small basin surrounded by a large and attractive
suboptimal one. Trap functions are the designed example, and they are the reason
"the algorithm keeps improving" is not by itself evidence of progress toward the
answer.

Rastrigin is the multimodal instrument this lab uses from Phase 1 onward:

$$f(x) = 10d + \sum_{i=1}^{d}\left[x_i^2 - 10\cos(2\pi x_i)\right], \qquad x \in [-5.12, 5.12]^d$$

with its minimum at $f(0) = 0$. Structurally it is Sphere plus a cosine ripple.
The $x_i^2$ term is a wide bowl pointing at the origin, and the cosine term puts
a dip near every integer coordinate. A local search sees only the ripple and
stops at the nearest dip. Anything with an escape mechanism can make use of the
bowl. That contrast is what makes Rastrigin the right function for turning the
local optimum problem into a measurement instead of a claim.

## Telling a local optimum from the global one

In general you cannot, unless you have an exact method or already know the
answer. This is the practical face of `03-exact-vs-approximate.md`. What is
available:

Synthetic benchmarks with a known $x^*$, which is why the lab starts with Sphere
and Rastrigin rather than a real dataset. Exact solvers on small instances, which
give ground truth in a regime where a metaheuristic can be calibrated before
being trusted on larger ones. A valid lower bound on $f(x^*)$, which turns a
result into a gap. And agreement across many independent runs, which is weak
evidence, since it is equally consistent with one large deceptive basin. Treat
that last one as a hint and never as a conclusion.

## What this means for the lab

Phase 2 and Phase 3 both exist to answer the question raised here: what to do
when every neighbour is worse. Before either of them is implemented, the failure
needs to be on record as a measurement rather than an assertion. That is the
Phase 1 experiment: the same hill climber, the same budget, on Sphere and on
Rastrigin.

## References

- Hoos, H., Stützle, T. *Stochastic Local Search* (2004), ch. 1 to 2.
- Mladenović, N., Hansen, P. "Variable Neighbourhood Search", *Computers & OR* 24(11), 1997.
- Goldberg, D. "Simple Genetic Algorithms and the Minimal Deceptive Problem" (1987).
- Törn, A., Žilinskas, A. *Global Optimization* (1989).

## Open questions

- Should the lab measure the basin structure directly, by restarting the hill
  climber many times and recording the distribution of distinct local optima? It
  is cheap on Rastrigin and would say how multimodal the instrument actually is
  at each dimension.
