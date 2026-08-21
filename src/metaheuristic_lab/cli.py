"""Command line interface, so an experiment can be repeated without writing code.

Built on ``argparse`` from the standard library. It is verbose compared with
third-party alternatives, but it is already installed and every Python
programmer can read it.
"""

import argparse
import sys
from collections.abc import Sequence

from metaheuristic_lab import __version__


def build_parser() -> argparse.ArgumentParser:
    """Return the argument parser for the ``mhlab`` command."""
    parser = argparse.ArgumentParser(
        prog="mhlab",
        description="Metaheuristic Lab research CLI.",
    )
    parser.add_argument("--version", action="version", version=f"mhlab {__version__}")
    parser.add_subparsers(dest="command", metavar="COMMAND")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Parse arguments and dispatch to a subcommand."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
