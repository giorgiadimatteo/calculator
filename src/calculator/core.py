import re

NUMBER = r"([+-]?\d+(?:\.\d+)?)"
EXPRESSION_PATTERN = re.compile(rf"\s*{NUMBER}?\s*([+\-*/])\s*{NUMBER}\s*")


def add(x, y):
    return x + y


def sub(x, y):
    return x - y


def mul(x, y):
    return x * y


def div(x, y):
    return x / y


operations = {
    "+": add,
    "-": sub,
    "*": mul,
    "/": div,
}


def calculate(expression, memory):
    match = EXPRESSION_PATTERN.fullmatch(expression)
    if match is None:
        raise ValueError("Invalid input. Please try again.")
    x, op, y = match.groups()
    y = float(y)
    if x is not None:
        x = float(x)
    else:
        if memory is not None:
            x = memory
        else:
            raise ValueError("No previous result. Enter a full expression, e.g. 5+2.")
    result = operations[op](x, y)
    return result
