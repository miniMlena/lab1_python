from compoze import calculate


def main() -> None:
    """
    Обязательнная составляющая программ, которые сдаются. Является точкой входа в приложение
    :return: Данная функция ничего не возвращает
    """

    print("Добро пожаловать в калькулятор M2!")
    print(
        "Он поддерживает операции +, -, *, /, **, //, %, унарные + и -, а также скобки."
    )
    print('Для выхода из программы введите "выход" или "exit".')

    while True:
        expression = input("\nВведите математическое выражение: ").strip()

        if expression.lower() in ("выход", "выйти", "exit", "quit"):
            print("Выход из программы.")
            break

        try:
            answer = calculate(expression)
            print("Ответ:", answer)
        except Exception as e:
            print("Ошибка:", e)


if __name__ == "__main__":
    main()
