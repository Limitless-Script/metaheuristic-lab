# Metaheuristic

Phase 0, foundations.

## What a metaheuristic is

A metaheuristic is a problem-independent strategy that guides a subordinate
heuristic. The prefix means "beyond": it sits above the problem-specific rules
and decides how they get applied, without knowing anything about the problem
itself.

Glover coined the term in 1986 when he introduced tabu search. The definition
most people work from comes from Blum and Roli's 2003 survey: metaheuristics are
high-level strategies that combine exploration of the search space with
exploitation of what the search has already learned, in order to escape local
optima.

## The question that defines them

A heuristic answers "which neighbour should I move to?". A metaheuristic answers
"what do I do when every neighbour is worse?", which is the local optimum
problem from `01-heuristic.md`. Each metaheuristic is a different answer to that
one question:

| Metaheuristic | How it escapes |
| --- | --- |
| Simulated annealing | accepts a worse move with probability $e^{-\Delta f / T}$ |
| Tabu search | forbids recently visited moves, so the search has to go elsewhere |
| Genetic algorithm | keeps a population and recombines solutions that are far apart |
| Particle swarm | momentum, plus attraction toward the best solution the swarm has seen |
| Iterated local search | perturbs the local optimum, then re-optimises |
| Ant colony | a shared pheromone trail biases how future solutions get built |

## Ways to classify them

By how many solutions they hold at once. Trajectory methods such as simulated
annealing, tabu search and iterated local search keep a single current solution
and walk a path through $S$. Population methods such as GA, PSO and ant colony
keep many at once, which gives them parallelism and a natural supply of
diversity. This roadmap covers GA in Phase 2 and PSO in Phase 3, both population
methods.

By whether they remember anything. Simulated annealing depends only on the
current state, so it is a Markov chain. Tabu search keeps a list of forbidden
moves, ant colony keeps a pheromone matrix, and PSO keeps each particle's own
best position along with the swarm's best.

By whether they come with a nature metaphor. GA borrows from evolution, PSO from
flocking, simulated annealing from metallurgy, ant colony from foraging. The
metaphor is a source of intuition, not of evidence. There is a large literature
of algorithms whose novelty is entirely in the metaphor, and Sörensen (2015) is
the standard critique. This lab compares mechanisms and evidence rather than
metaphors, which is AGENTS.md principle 5.

## The shape they all share

Almost every metaheuristic fills in this loop:

```
create one or more starting solutions
while the stopping condition is not met:
    generate new candidates       # mutation, crossover, velocity update
    evaluate them                 # calls to the objective function
    decide which ones to keep     # selection pressure
    update whatever is remembered # best so far, pheromone, tabu list, pbest/gbest
return the best solution found
```

The `Optimizer` base class in `src/metaheuristic_lab/core/optimizer.py` exists
because of that shared shape. `optimize(problem, seed)` is the loop, and
`parameters()` reports the settings that make one instance of it different from
another.

## No Free Lunch

Wolpert and Macready proved in 1997 that if you average over all possible
objective functions, every search algorithm performs identically. If algorithm
$A$ beats $B$ on some class of problems, then $B$ beats $A$ on the rest.

Two things follow for this lab. First, "the best algorithm" means nothing
without saying on what. A claim has to be scoped: "better on Rastrigin at
$d = 30$ over 30 seeds" rather than "better". Second, performance comes from
matching structure, so an algorithm wins when its bias happens to fit the shape
of the problem. That is why Phase 5 works on hybrids and why Phase 4 fixes a
benchmark suite before any comparison is attempted.

The theorem is often overstated. Real problems are not drawn uniformly from all
possible functions, and the assumption it needs (closure under permutation) does
not hold for structured landscapes. Treat it as a warning against unscoped
claims rather than proof that the choice of algorithm does not matter.

## Parameters

Every metaheuristic has settings: population size, mutation rate, inertia
weight, cooling schedule. Their values often matter more than which algorithm
you picked. Three consequences.

`OptimizationResult.parameters` stores them on every run, because a result
without its parameters cannot be reproduced. Comparing a carefully tuned
algorithm against an untuned one measures tuning effort rather than algorithm
quality. And letting an algorithm adjust its own settings during the run is one
answer to the whole problem, which is what Phase 5 is about.

## What this means for the lab

A metaheuristic is a template rather than an algorithm. To instantiate one you
choose a representation, an objective, a set of operators and a set of
parameters. All four are decisions, and all four get recorded with the
experiment. The roadmap follows from that: understand the template in Phases 0
and 1, fill it in twice with GA and PSO, measure carefully in Phase 4, then
start combining things in Phase 5.

## References

- Glover, F. "Future Paths for Integer Programming and Links to Artificial Intelligence" (1986).
- Blum, C., Roli, A. "Metaheuristics in Combinatorial Optimization", *ACM Computing Surveys* 35(3), 2003.
- Wolpert, D., Macready, W. "No Free Lunch Theorems for Optimization", *IEEE TEC* 1(1), 1997.
- Sörensen, K. "Metaheuristics, the Metaphor Exposed", *ITOR* 22(1), 2015.
- Talbi, E-G. *Metaheuristics: From Design to Implementation* (2009).

## Open questions

- Where does the lab draw the line between a variant and a new algorithm? This
  needs answering before Phase 5, where hybrids multiply. One candidate rule:
  changing only parameter values gives a configuration, changing an operator
  gives a variant, and changing the loop itself gives a new algorithm.
