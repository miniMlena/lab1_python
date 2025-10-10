from src.errors import CalcError
from src.constants import TOKEN_RE, OPERATORS

Token = tuple[str, float | None]  # ("NUM", 12.5) или ("+", None) и т.д.


def tokenize(text: str) -> list:
    """
    Разбивает строку на токены: числа и операторы.
    Для числа кладём ("NUM", float_value).
    Для оператора кладём (символ, None).
    :param: Выражение, введённое пользователем
    :return: Список токенов
    """

    if not text:
        raise CalcError("Пустой ввод")

    pos = 0  # Текущее положение в строке
    out: list[Token] = []

    while pos < len(text):
        m = TOKEN_RE.match(text, pos)
        if not m:
            # "Хвост" строки, на  котором застряли
            raise CalcError(f"Некорректный ввод около: '{text[pos:]}'")

        t = m.group(1)
        pos = m.end()

        # Обработка бинарных операторов и скобок:
        if t in OPERATORS or t in "()":
            out.append((t, None))
        # Обработка унарных операторов перед скобками:
        elif t == "+(":
            if len(out) > 0 and (out[-1][0] == "NUM" or out[-1][0] == ")"):
                out.append(("+", None))
                out.append(("(", None))
            else:
                out.append(("(", None))
        elif t == "-(":
            if len(out) > 0 and (out[-1][0] == "NUM" or out[-1][0] == ")"):
                out.append(("-", None))
                out.append(("(", None))
            else:
                out.append((t, None))
        # Обработка чисел и унарных операторов перед ними:
        else:
            if len(out) > 0 and out[-1][0] == "NUM" and t[0] in ("+", "-"):
                out.append((t[0], None))
                t = t[1::]
            out.append(("NUM", float(t)))

    return out
