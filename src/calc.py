from errors import CalcError

OPS = {"+", "-", "*", "/", "**", "//", "%"}

def calculate_rpn(expr: str) -> float:
    if not expr or not expr.strip():
        raise CalcError("Пустой ввод")

    st: list[float] = []
    for tok in expr.split():
        if tok in OPS:
            if len(st) < 2:
                raise CalcError("Недостаточно операндов")
            b = st.pop()       # второе число
            a = st.pop()       # первое число
            if tok == "+": st.append(a + b)
            elif tok == "-": st.append(a - b)
            elif tok == "*": st.append(a * b)
            elif tok == "/":
                if b == 0:
                    raise CalcError("Деление на ноль")
                st.append(a / b)
            elif tok == "**": st.append(a ** b)
            elif tok == "//":
                if a != int(a) or b != int(b):
                    raise CalcError("Целочисленное деление опредленно только для целых чисел")
                elif b == 0:
                    raise CalcError("Деление на ноль")
                st.append(a // b)
            elif tok == "%":
                if a != int(a) or b != int(b):
                    raise CalcError("Остаток от деления определен только для целых чисел")
                elif b == 0:
                    raise CalcError("Остаток от деления на ноль")
                st.append(a % b)
        else:
            try:
                st.append(float(tok))
            except ValueError:
                raise CalcError(f"Не число и не оператор: {tok}")

    if len(st) != 1:
        raise CalcError("Лишние данные в выражении")
    return st[0]


#print(calculate_rpn("5 10 2.8 / 4 * + 3 -"))
# calculate_rpn("5 1 2 + 4 * + 3 -")