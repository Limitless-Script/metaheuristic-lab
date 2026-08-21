# RESEARCH

Index of the research documentation. Theory notes live in `docs/theory/`, and
working notes in `docs/notes/`.

## Phase 0, foundations

- [Algorithm](docs/theory/00-algorithm.md): definition, complexity, and why you
  cannot try every solution.
- [Heuristic](docs/theory/01-heuristic.md): bounded rationality, constructive and
  improvement heuristics, local optima.
- [Metaheuristic](docs/theory/02-metaheuristic.md): the shared loop, ways to
  classify them, No Free Lunch.
- [Exact and approximate methods](docs/theory/03-exact-vs-approximate.md): proven
  ratios against empirical evidence.
- [Exploration and exploitation](docs/theory/04-exploration-vs-exploitation.md):
  the central trade-off and how to measure it.

## Reading list

Cited across the Phase 0 notes:

| Work | Used for |
| --- | --- |
| Knuth, *TAOCP* Vol. 1 section 1.1 | what an algorithm is |
| Garey and Johnson, *Computers and Intractability* (1979) | NP-hardness |
| Blum and Roli, *ACM CSUR* 35(3), 2003 | metaheuristics survey and taxonomy |
| Wolpert and Macready, *IEEE TEC* 1(1), 1997 | No Free Lunch |
| Sörensen, *ITOR* 22(1), 2015 | critique of metaphor-driven algorithms |
| Talbi, *Metaheuristics: From Design to Implementation* (2009) | design patterns |
| Črepinšek et al., *ACM CSUR* 45(3), 2013 | exploration and exploitation survey |
| Vazirani, *Approximation Algorithms* (2001) | approximation ratios, PTAS and FPTAS |
| Fournier-Viger et al., HUIM survey (2019) | groundwork for Phase 6 |

Not read yet, queued for the phase that needs them:

- Holland, *Adaptation in Natural and Artificial Systems* (1975), Phase 2.
- Goldberg, *Genetic Algorithms in Search, Optimization and Machine Learning* (1989), Phase 2.
- Kennedy and Eberhart, "Particle Swarm Optimization" (1995), Phase 3.
- Clerc and Kennedy, constriction factor, *IEEE TEC* 6(1), 2002, Phase 3.
- Derrac et al., "A practical tutorial on the use of nonparametric statistical tests" (2011), Phase 4.
- Liu and Qu, HUI-Miner (2012), and Zida et al., EFIM (2015), Phase 6.

## Conventions

Every problem is written as minimisation, and maximisation problems get their
sign flipped (`core.problem.Problem`). Every run takes an explicit integer seed
(`core.seed`). Cost is reported in objective evaluations as well as in seconds.
