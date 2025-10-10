from src.compoze import calculate


def main() -> None:
    """
    Точка входа в приложение. Здесь пользователь вводит своё выражение и получает ответ
    :return: Данная функция ничего не возвращает
    """

    print("Добро пожаловать в калькулятор M2!")
    print(
        "Калькулятор поддерживает операции +, -, *, /, **, //, %, унарные + и -, а также скобки."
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
