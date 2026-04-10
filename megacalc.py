# ==========================
#    🚀 МОЙ КРУТОЙ КАЛЬКУЛЯТОР 🚀
# ==========================
#        Автор: [mitherly]
# ==========================

import math


def add(x, y):
    return x + y


def subtract(x, y):
    return x - y


def multiply(x, y):
    return x * y


def divide(x, y):
    try:
        return x / y
    except ZeroDivisionError:
        return "Деление на ноль невозможно!"


def power(x, y):
    return x ** y


def sqrt(x):
    if x < 0:
        return "Невозможно извлечь квадратный корень из отрицательного числа!"
    return math.sqrt(x)


def log(x, base=10):
    try:
        return math.log(x, base)
    except ValueError:
        return "Некорректное значение для логарифма!"


def factorial(x):
    if not isinstance(x, int) or x < 0:
        return "Факториал допустим только для неотрицательных целых чисел!"
    return math.factorial(x)


def get_number(prompt):
    while True:
        try:
            num = float(input(prompt))
            return num
        except ValueError:
            print("Пожалуйста, введите число!")


def main():
    # титульник
    print("\n" + "=" * 50)
    print(" " * 10 + "🚀 Калькулятор для гигичадов 🚀")
    print("=" * 50)
    print(" " * 12 + "Автор: mitherly")
    print("=" * 50)
    print("Доступные операции:")
    print("1. Сложение (+)")
    print("2. Вычитание (-)")
    print("3. Умножение (*)")
    print("4. Деление (/)")
    print("5. Возведение в степень (^)")
    print("6. Квадратный корень (√)")
    print("7. Логарифм (log)")
    print("8. Факториал (!)")
    print("0. Выход")
    print("=" * 50)

    while True:
        choice = input("Выберите операцию (0-8): ")

        if choice == '0':
            print("Спасибо за использование калькулятора. До свидания!")
            break

        elif choice in ['1', '2', '3', '4', '5']:
            num1 = get_number("Введите первое число: ")
            num2 = get_number("Введите второе число: ")

            if choice == '1':
                print(f"{num1} + {num2} = {add(num1, num2)}")
            elif choice == '2':
                print(f"{num1} - {num2} = {subtract(num1, num2)}")
            elif choice == '3':
                print(f"{num1} * {num2} = {multiply(num1, num2)}")
            elif choice == '4':
                result = divide(num1, num2)
                print(f"{num1} / {num2} = {result}")
            elif choice == '5':
                num2_int = int(num2)
                print(f"{num1} ^ {num2_int} = {power(num1, num2_int)}")

        elif choice == '6':
            num = get_number("Введите число для извлечения квадратного корня: ")
            result = sqrt(num)
            print(f"√{num} = {result}")

        elif choice == '7':
            num = get_number("Введите число для логарифма: ")
            base_input = input("Введите основание логарифма (или оставьте пустым для логарифма по основанию 10): ")
            if base_input.strip() == '':
                result = log(num)
            else:
                try:
                    base = float(base_input)
                    result = log(num, base)
                except ValueError:
                    result = "Некорректное основание логарифма!"
            print(f"Логарифм: {result}")

        elif choice == '8':
            num = get_number("Введите целое число для факториала: ")
            if not num.is_integer():
                print("Факториал допустим только для целых чисел!")
            else:
                result = factorial(int(num))
                print(f"{int(num)}! = {result}")

        else:
            print("Некорректный выбор. Попробуйте снова.")

        print("-" * 50)


if __name__ == "__main__":
    main()