from errors import is_input_valid, are_tokens_valid
from tok import tokenize
from to_rpn import infix_to_rpn
from calc_rpn import calculate_rpn


def calculate(expression: str) -> float:
    is_input_valid(expression)
    expression = tokenize(expression)
    are_tokens_valid(expression)
    return calculate_rpn(infix_to_rpn(expression))
