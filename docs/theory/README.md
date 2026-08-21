# Theory notes

Each note is written before the code it describes, following AGENTS.md principle 1.

## Phase 0, foundations

| Note | Question it answers |
| --- | --- |
| [00-algorithm.md](00-algorithm.md) | What is an algorithm, and why can you not just try every solution? |
| [01-heuristic.md](01-heuristic.md) | What does a heuristic give up to run in reasonable time? |
| [02-metaheuristic.md](02-metaheuristic.md) | What makes a strategy *meta*, and what does No Free Lunch stop you claiming? |
| [03-exact-vs-approximate.md](03-exact-vs-approximate.md) | Where do metaheuristics sit next to exact and approximation algorithms? |
| [04-exploration-vs-exploitation.md](04-exploration-vs-exploitation.md) | What is the trade-off inside every metaheuristic, and how do you measure it? |

## Phase 1, optimisation

| Note | Question it answers |
| --- | --- |
| [10-search-space.md](10-search-space.md) | What is $S$, and why are the encoding, constraints and neighbourhood decisions rather than givens? |
| [11-objective-function.md](11-objective-function.md) | What must $f$ provide, and which of its properties decide how hard the problem is? |
| [12-local-and-global-optima.md](12-local-and-global-optima.md) | Why does a local optimum belong to the neighbourhood rather than to $f$? |
| [13-hill-climbing.md](13-hill-climbing.md) | How does the baseline work, and what exactly is it predicted to fail at? |

Read them in order. Each one ends with open questions, which move to
`DECISIONS.md` once they are settled.
