# @Author: Ibrahim Bashir
# @Date: 8 December 2026
# @Version: 1.0.0
# This script tries every True/False assignment and looks for countermodels.

from itertools import product

from formula import evaluate, parse, variables_in

# 2 ** 12 = 4096 rows. More variables than this gets slow, so we stop.
MAX_VARIABLES = 12


def find_countermodels(premise_texts, conclusion_text):
    """Return (names, countermodels).

    A countermodel is an assignment where every premise is True and the
    conclusion is False.
    """
    premises = [parse(text) for text in premise_texts]
    conclusion = parse(conclusion_text)

    # Collect every variable name that appears anywhere.
    names = set(variables_in(conclusion))
    for premise in premises:
        names |= variables_in(premise)
    names = sorted(names)

    if len(names) > MAX_VARIABLES:
        raise ValueError(f"Please use at most {MAX_VARIABLES} different variables.")

    countermodels = []
    # product([True, False], repeat=n) gives every combination of n values.
    for combination in product([True, False], repeat=len(names)):
        values = dict(zip(names, combination))
        premises_hold = all(evaluate(p, values) for p in premises)
        if premises_hold and not evaluate(conclusion, values):
            countermodels.append(values)
    return names, countermodels


def truth_table_rows(premise_texts, conclusion_text):
    # Return every row as (values, premise_results, conclusion_result).
    premises = [parse(text) for text in premise_texts]
    conclusion = parse(conclusion_text)
    names = set(variables_in(conclusion))
    for premise in premises:
        names |= variables_in(premise)
    names = sorted(names)
    if len(names) > MAX_VARIABLES:
        raise ValueError(f"Please use at most {MAX_VARIABLES} different variables.")

    rows = []
    for combination in product([True, False], repeat=len(names)):
        values = dict(zip(names, combination))
        premise_results = [evaluate(p, values) for p in premises]
        rows.append((values, premise_results, evaluate(conclusion, values)))
    return names, rows