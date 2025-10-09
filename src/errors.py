from constants import OPERATORS


class CalcError(Exception):
    """Понятные ошибки калькулятора."""

    pass


def is_input_valid(expr: str) -> None:
    # Проверка скобочной последовательности:
    brackets_count = 0
    for i in expr:
        if i == "(":
            brackets_count += 1
        elif i == ")":
            brackets_count -= 1
        if brackets_count < 0:
            raise CalcError("Неверная скобочная последовательность.")
    if brackets_count > 0:
        raise CalcError("Неверная скобочная последовательность.")

    if expr.replace(" ", "").find("()") != -1:
        raise CalcError("Пустое выражение в скобках.")


def are_tokens_valid(toks: list) -> None:
    if toks[0][0] in OPERATORS:
        raise CalcError("Не унарный оператор в начале выражения.")

    for i in range(len(toks) - 1):
        if toks[i][0] in ("(", "-(", "+(") and toks[i + 1][0] in OPERATORS:
            raise CalcError("Не унарный оператор в начале выражения в скобках.")
