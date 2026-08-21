"""Command line interface, so an experiment can be repeated without writing code.

Built on ``argparse`` from the standard library. It is verbose compared with
third-party alternatives, but it is already installed and every Python
programmer can read it.
"""

import argparse
import sys
from collections.abc import Sequence

from metaheuristic_lab import __version__
from metaheuristic_lab.algorithms import ALGORITHMS
from metaheuristic_lab.benchmarks import BENCHMARKS, get_benchmark
from metaheuristic_lab.experiments import run_experiment


def build_parser() -> argparse.ArgumentParser:
    """Return the argument parser for the ``mhlab`` command."""
    parser = argparse.ArgumentParser(
        prog="mhlab",
        description="Metaheuristic Lab research CLI.",
    )
    parser.add_argument("--version", action="version", version=f"mhlab {__version__}")
    subcommands = parser.add_subparsers(dest="command", metavar="COMMAND")

    run = subcommands.add_parser("run", help="run an optimizer over several seeds")
    run.add_argument("--problem", choices=sorted(BENCHMARKS), default="sphere")
    run.add_argument("--algorithm", choices=sorted(ALGORITHMS), default="hill_climbing")
    run.add_argument("--dimension", type=int, default=2, help="number of variables")
    run.add_argument("--runs", type=int, default=30, help="independent runs")
    run.add_argument("--seed", type=int, default=2024, help="base seed for the whole batch")
    run.add_argument("--step-size", type=float, default=0.1)
    run.add_argument("--budget", type=int, default=10_000, help="evaluations per run")

    return parser


def run_command(args: argparse.Namespace) -> int:
    """Run one experiment and print its summary."""
    problem = get_benchmark(args.problem, args.dimension)
    optimizer = ALGORITHMS[args.algorithm](
        step_size=args.step_size,
        max_evaluations=args.budget,
    )
    summary, _ = run_experiment(optimizer, problem, args.seed, args.runs)

    print(f"{summary.algorithm} on {summary.problem} (d={summary.dimension})")
    print(f"  runs           {summary.runs}, base seed {summary.base_seed}")
    print(f"  budget         {summary.evaluations_per_run} evaluations/run")
    print(f"  parameters     {summary.parameters}")
    print(f"  best           {summary.best:.6g}")
    print(f"  median         {summary.median:.6g}")
    print(f"  IQR            {summary.iqr:.6g}")
    print(f"  worst          {summary.worst:.6g}")
    print(f"  mean +- std    {summary.mean:.6g} +- {summary.std:.6g}")
    print(f"  mean runtime   {summary.mean_runtime_seconds:.4f} s")
    for name, value in summary.metrics.items():
        print(f"  {name:<14} {value:.4f}")
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    """Parse arguments and dispatch to a subcommand."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "run":
        return run_command(args)

    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
