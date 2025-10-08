import re
from errors import CalcError

# TOKEN_RE = re.compile(r"\s*(\d+(?:\.\d+)?|[+\-*/])")
TOKEN_RE = re.compile(r"""
\s*
(
  [+-]?\d+(?:\.\d+)?
  | \*\*
  | //
  | [+\-*/()%]
)
""", re.VERBOSE)

Token = tuple[str, float | None]  # ("NUM", 12.5) или ("+", None) и т.д.

def tokenize(text: str) -> list:
    '''
    Разбить строку на токены: числа и операторы.
    Для числа кладём ("NUM", float_value).
    Для оператора кладём (символ, None).
    В конец добавляем ("EOF", None).
    '''
    text = text.strip()

    if not text:
        raise CalcError("Пустой ввод")

    pos = 0
    out: list[Token] = []

    while pos < len(text):
        m = TOKEN_RE.match(text, pos)
        if not m:
            # Покажем "хвост" строки, на  котором застряли — это удобно при отладке.
            raise CalcError(f"Некорректный ввод около: '{text[pos:]}'")

        t = m.group(1)
        pos = m.end()

        if t in "+-**//%()":
            out.append((t, None))
        else:
            out.append(("NUM", float(t)))

    out.append(("EOF", None))
    return out

print(tokenize("                  (10.8 - 0.8) // -4 + -5.7 ** 2 % 5    "))