# @Author: Ibrahim Bashir
# @Date: 8 December 2026
# @Version: 1.1.0

"""Command-line program: check whether a conclusion follows from premises.

Example:
    python main.py "p -> q" "q" --conclusion "p"
"""

import argparse
import sys

from checker import find_countermodels, truth_table_rows

# Version shown by "--version". Change it for each release.
__version__ = "1.0.0"


def show(value):
    # Print True/False as T/F so the table stays narrow.
    return "T" if value else "F"


def print_table(premises, conclusion):
    names, rows = truth_table_rows(premises, conclusion)
    header = names + [f"[{p}]" for p in premises] + [f"=> {conclusion}"]
    print("  ".join(header))
    for values, premise_results, conclusion_result in rows:
        cells = [show(values[n]) for n in names]
        cells += [show(r) for r in premise_results]
        cells.append(show(conclusion_result))
        print("  ".join(cells))
    print()


def pause_if_packaged():
    """Keep the window open when the .exe was double-clicked.

    A packaged program that finishes instantly makes its window vanish
    before you can read it. sys.frozen is only set inside the .exe.
    """
    if getattr(sys, "frozen", False):
        input("Press Enter to close this window...")


def main():
    parser = argparse.ArgumentParser(description="Find countermodels.")
    parser.add_argument("--version", action="version", version=__version__)
    parser.add_argument("premises", nargs="*", help="premises, each in quotes")
    parser.add_argument("--conclusion", required=True, help="the claim to test")
    parser.add_argument("--table", action="store_true", help="print the truth table")

    # No arguments at all: the .exe was probably double-clicked. Show help.
    if len(sys.argv) == 1:
        parser.print_help()
        print()
        print('Example: countermodel.exe "p -> q" "q" --conclusion "p"')
        pause_if_packaged()
        return

    arguments = parser.parse_args()

    try:
        if arguments.table:
            print_table(arguments.premises, arguments.conclusion)
        names, countermodels = find_countermodels(
            arguments.premises, arguments.conclusion
        )
    except ValueError as problem:
        print(f"Problem with your input: {problem}")
        sys.exit(1)

    if not countermodels:
        print("No countermodel found: the conclusion follows from the premises.")
        return

    print(f"Found {len(countermodels)} countermodel(s). The conclusion does NOT follow.")
    for values in countermodels:
        pairs = ", ".join(f"{n} = {show(values[n])}" for n in names)
        print(f"  Countermodel: {pairs}")


if __name__ == "__main__":
    main()