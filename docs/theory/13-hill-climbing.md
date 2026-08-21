# Hill climbing

Phase 1, optimisation.

The first algorithm implemented in this lab, and the baseline every later phase
has to beat (AGENTS.md principle 7).

## The algorithm

```
x <- a starting solution
repeat until the budget runs out:
    x' <- a neighbour of x                # variation
    if f(x') <= f(x):                     # we are minimising
        x <- x'
return x
```

That is all of it. No memory beyond the current point, no population, and no way
to accept a worse solution. Those absences are the reason it makes a good first
implementation: it exploits and never explores, which isolates the exact failure
that Phases 2 and 3 are meant to fix.

## Variants

| Variant | How the neighbour is chosen | Notes |
| --- | --- | --- |
| Steepest ascent | evaluate all of $N(x)$ and take the best | costs $|N(x)|$ evaluations per step, undefined when $N$ is continuous |
| First improvement | scan $N(x)$ and take the first improver | cheaper per step, depends on the scan order |
| Stochastic | sample one neighbour at random | one evaluation per step, the only option for continuous $N$ |
| Random restart | start again from a fresh random point once stuck | the simplest escape mechanism there is |

For a continuous space, $N(x)$ is an uncountable ball, so the first two are not
available without discretising it. This lab implements the stochastic variant,
which is also known as a (1+1) evolution strategy:

$$x' = \text{clip}\left(x + \sigma \cdot \mathcal{N}(0, I),\ l,\ u\right)$$

and accepts $x'$ when $f(x') \le f(x)$.

Two implementation details are worth stating, because both affect the results.
Acceptance uses $\le$ rather than $<$, so the search can drift across a plateau
instead of stopping on it. On Sphere and Rastrigin exact ties have probability
zero so this costs nothing, but it is the right default and it will matter on
discrete problems. And points outside the box get clipped, per
`10-search-space.md`. On both benchmarks the optimum is in the interior, so
clipping cannot flatter the result.

## The step size

$\sigma$ is the only setting, and it is the exploration and exploitation dial
from `04-exploration-vs-exploitation.md` in its simplest form.

Make $\sigma$ too small and almost every proposal is accepted, but each step
covers almost no ground. The search creeps along and cannot cross even a narrow
ridge between two valleys.

Make $\sigma$ too large and proposals land far away, where they are almost always
worse. The acceptance rate collapses and the budget goes on rejections. In the
limit this is random sampling with extra steps.

Rechenberg's 1/5th success rule is the classic fix: measure the fraction of
proposals accepted over a window, increase $\sigma$ if it is above a fifth and
decrease it if below. Adaptive step sizes belong to Phase 5, so Phase 1 keeps
$\sigma$ fixed and treats that as the baseline the adaptive version has to beat.
The acceptance rate is recorded from the start so that comparison has somewhere
to begin.

## How it fails, and why that is useful

Hill climbing reaches a local optimum and then stops making progress. On a
unimodal landscape that local optimum is the global one and the method works
beautifully. On a multimodal landscape it returns whichever local optimum owns
the valley it happened to start in, so the quality of the answer is decided by
the random initialisation rather than by the search.

That gives a prediction for the Phase 1 experiment, written down here before the
run so the result can confirm or refute it:

1. On Sphere, the climber should get close to $f = 0$ with little variation
   between seeds, because every seed is in the same valley.
2. On Rastrigin, it should stall at some value well above zero, and the results
   should vary a lot between seeds, because each seed lands in a different valley
   and the returned value is a sample from the distribution of local optima
   rather than an estimate of the optimum.

The second prediction is the local optimum problem in measurable form. Reporting
the best of 30 runs would hide it completely, which is the concrete reason for
D-003.

## Where it goes in later phases

| Phase | What it adds over hill climbing |
| --- | --- |
| Random restart | independent retries, carrying nothing between them |
| Simulated annealing | accepts worse moves with probability $e^{-\Delta f / T}$ |
| GA (Phase 2) | a population, and recombination of distant solutions |
| PSO (Phase 3) | a population with velocity and a shared best |
| Memetic (Phase 5) | a population with hill climbing running inside it |

That last row is worth noticing now. Hill climbing does not get thrown away once
GA and PSO arrive. It becomes the part that refines solutions inside them. A
metaheuristic supplies the exploration; a local search turns it into quality.

## Cost

Each step generates one neighbour, which is $O(d)$, and makes one evaluation.
Over a budget of $B$ evaluations that is $O(Bd)$ plus $B$ evaluation costs.
Memory is $O(d)$, since there is one point to keep. There is no guarantee of
reaching the global optimum and no bound on how far away it stops.

## References

- Russell, S., Norvig, P. *Artificial Intelligence: A Modern Approach*, ch. 4.
- Rechenberg, I. *Evolutionsstrategie* (1973).
- Hoos, H., Stützle, T. *Stochastic Local Search* (2004).
- Auger, A., Hansen, N. "Theory of Evolution Strategies: A New Perspective" (2011).

## Open questions

- Settled by E-002 and D-009: whether a fixed $\sigma$ or the 1/5th rule is the
  fairer Phase 5 baseline. The sweep found no single good value, since Sphere
  wants the smallest step tested and Rastrigin wants one around 1.0. The lab
  fixes $\sigma = 0.1$ and publishes the sweep beside it, so an adaptive step
  size has to beat the best swept value rather than the declared one.
- E-002 also showed the acceptance rate falling monotonically with $\sigma$ on
  both landscapes, which makes it a proxy for step size rather than for how well
  the search is going. Useful as a control signal for the 1/5th rule, not as a
  measure of quality.
