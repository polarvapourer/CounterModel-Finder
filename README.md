# Countermodel finder

A small command-line program that checks whether a conclusion follows from a set of premises in propositional logic. It tries every true/false combination of the variables and prints each countermodel it finds. A countermodel is a case where every premise is true and the conclusion is false.

Python standard library only. No network access, no accounts, no API keys.

## Download

- [Download CounterModel-Finder.exe (v1.0.0, Windows)](https://github.com/polarvapourer/CounterModel-Finder/releases/download/v1.0.0/CounterModel-Finder.exe)
- [Latest release](https://github.com/polarvapourer/CounterModel-Finder/releases/latest)

## Requirements

Python 3.9 or newer.

```bash
python --version
```

## Usage

Run it from the project folder. Put each formula in double quotes.

```bash
python main.py "p -> q" "q" --conclusion "p"
```

Output:

```text
Found 1 countermodel(s). The conclusion does NOT follow.
  Countermodel: p = F, q = T
```

Add `--table` to print the full truth table first.

```bash
python main.py "p -> q" "q" --conclusion "p" --table
```

If the conclusion follows, the program prints "No countermodel found".

### Checking only the premises a step cites

Run the check twice: once with all the premises, then with only the ones a step cites as its reason. A step that passes the first run and fails the second relies on something it did not cite.

```bash
python main.py "p -> q" "p" --conclusion "q"
python main.py "p -> q" --conclusion "q"
```

The first finds no countermodel. The second finds one (p = F, q = F).

## Formula syntax

| Symbol | Meaning |
| --- | --- |
| `~` | not |
| `&` | and |
| `\|` | or |
| `->` | if ... then |
| `( )` | grouping |

Variables are names such as `p`, `q` or `rain2`. Precedence from tightest to loosest: `~`, `&`, `|`, `->`.

## Limits

Formulas are limited to 200 characters and 12 different variables. The program checks the logic of the formulas you type. It cannot tell whether those formulas say what the original English sentence said.

## Tests

```bash
python -m unittest -v
```

The tests use invented examples only.

## License

See [LICENSE](https://github.com/polarvapourer/CounterModel-Finder/blob/main/LICENSE).

## Refrences

Gao, Y. and Si, X. (2026). Tracepiler: Reasoning traces as programs: A language and checked verdicts for natural-language reasoning. arXiv. Available at: [Tracepiler: Reasoning traces as programs: A language and checked verdicts for natural-language reasoning Paper](https://arxiv.org/abs/2612.05963v1) .

