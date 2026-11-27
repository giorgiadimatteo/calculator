# Calculator

A command-line calculator written in Python. It adds, subtracts, multiplies and divides two numbers, and can reuse the last result in the next operation.

## Requirements

- Python 3.15 or later
- [uv](https://docs.astral.sh/uv/)

## Usage

From the project root, run:

```bash
uv run calculator
```

Enter one operation per line. To reuse the last result, start with an operator.

```text
Start with an operator (e.g. +2) to reuse the last result. Press Ctrl+D or Ctrl+C to exit.
Insert operation: 10 / 4
2.5
Insert operation: + 1.5
4.0
Insert operation: 2 * -5
-10.0
Insert operation: /0
Cannot divide by zero. Please try again.
Insert operation: -3
-13.0
```

A leading `-` or `+` followed by a single number is read as an operator. For example, `-3` subtracts 3 from the last result. In `-3+5`, the first `-` is the sign of `-3`.

Invalid input and division by zero leave the stored result unchanged.

## Tests

From the project root, run:

```bash
uv run pytest
```

The tests cover the four operations, negative numbers, reuse of the previous result, invalid input and division by zero.

## Input format

- Supported operators: `+`, `-`, `*`, `/`
- Numbers can be integers or decimals, with an optional sign. Use a dot as the decimal separator.
- Spaces are allowed around the operator and at both ends of the line.
- A sign must be attached to its number: `2 * -5` is valid, `2 * - 5` is not.

## Limitations

- Only one operation per line: `1+2+3` is rejected.
- `.5`, `5.` and scientific notation such as `1e3` are not accepted.
- The stored result is lost when the program exits.
- Calculations use Python floats, so some results show rounding errors. For example, `0.1+0.2` gives `0.30000000000000004`.