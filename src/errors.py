from src.constants import OPERATORS


class CalcError(Exception):
    """Понятные ошибки калькулятора."""

    pass


def is_input_valid(expr: str) -> None:
    """
    Проверяет введенное выражение на налчие некоторых ошибок в записи.
    Остальные возможноые ошибки проверяются в других функциях
    :param expr: Выражение, введённое пользователем
    :return: Данная функция ничего не возвращает
    """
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
    """
    Проверяет список токенов на наличие некоторых ошибок.
    Остальные возможные ошибки проверяются в других функциях
    :param toks: Список токенов, в который было преобразовано ведённое пользователем выражение
    :return: Данная функция ничего не возвращает
    """
    if toks[0][0] in OPERATORS:
        raise CalcError("Не унарный оператор в начале выражения.")

    for i in range(len(toks) - 1):
        if toks[i][0] in ("(", "-(", "+(") and toks[i + 1][0] in OPERATORS:
            raise CalcError("Не унарный оператор в начале выражения в скобках.")
