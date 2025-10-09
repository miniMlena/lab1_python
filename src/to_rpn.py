from constants import OPERATORS


def infix_to_rpn(tokens: list) -> str:
    """ """

    operator_stack = []
    output = []

    for tok in tokens:
        # Если это число:
        if tok[0] == "NUM":
            output.append(str(tok[1]))
        # Обработка скобок:
        elif tok[0] in "-(":
            operator_stack.append(tok[0])
        elif tok[0] == ")":
            while operator_stack and operator_stack[-1] not in (
                "(",
                "-(",
            ):
                output.append(operator_stack.pop())
            if operator_stack[-1] == "-(":
                output.append("-1 *")
            operator_stack.pop()  # Удалить '(' или '-('
        # Если это оператор:
        else:
            while (
                operator_stack
                and operator_stack[-1] in OPERATORS
                and precedence(tok[0]) <= precedence(operator_stack[-1])
            ):
                output.append(operator_stack.pop())
            operator_stack.append(tok[0])

    while operator_stack:
        output.append(operator_stack.pop())

    return " ".join(output)


def precedence(operator: str) -> int:
    # Определение приоритета операторов
    if operator == "+" or operator == "-":
        return 1
    if operator in ("*", "/", "//", "%"):
        return 2
    if operator == "**":
        return 3
    return 0
