from src.errors import CalcError
from src.constants import OPERATORS


def calculate_rpn(expr: str) -> float:
    """
    Вычисляет результат выражения в ОПЗ, используя стек
    :param expr: Выражение в ОПЗ
    :return: Результат вычислений
    """
    if not expr or not expr.strip():
        raise CalcError("Пустой ввод")

    stack: list[float] = []
    for tok in expr.split():
        if tok in OPERATORS:
            if len(stack) < 2:
                raise CalcError("Недостаточно операндов")
            b = stack.pop()  # второе число
            a = stack.pop()  # первое число
            if tok == "+":
                stack.append(a + b)
            elif tok == "-":
                stack.append(a - b)
            elif tok == "*":
                stack.append(a * b)
            elif tok == "/":
                if b == 0:
                    raise CalcError("Деление на ноль")
                stack.append(a / b)
            elif tok == "**":
                stack.append(a**b)
            elif tok == "//":
                if a != int(a) or b != int(b):
                    raise CalcError(
                        "Целочисленное деление опредленно только для целых чисел"
                    )
                elif b == 0:
                    raise CalcError("Деление на ноль")
                stack.append(a // b)
            elif tok == "%":
                if a != int(a) or b != int(b):
                    raise CalcError(
                        "Остаток от деления определен только для целых чисел"
                    )
                elif b == 0:
                    raise CalcError("Остаток от деления на ноль")
                stack.append(a % b)
        else:
            try:
                stack.append(float(tok))
            except ValueError:
                raise CalcError(f"Не число и не оператор: {tok}")

    if len(stack) != 1:
        raise CalcError("Лишние данные в выражении")
    return stack[0]
