from src.errors import is_input_valid, are_tokens_valid
from src.tok import tokenize
from src.to_rpn import infix_to_rpn
from src.calc_rpn import calculate_rpn


def calculate(expression: str) -> float:
    """
    Вызывает функции, необходимые для проверки и вычисления выражения от начала до конца
    :param expression: Выражение, введённое пользователем, которое необходимо посчитать
    :return: Возвращает результат вычислений
    """
    is_input_valid(expression)
    expression = tokenize(expression)
    are_tokens_valid(expression)
    return calculate_rpn(infix_to_rpn(expression))
