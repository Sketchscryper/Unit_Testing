# usage.py - демонстрация работы класса Number
from task import Number

def demonstrate_conversions():
    """Демонстрация преобразований чисел."""

    print("ДЕМОНСТРАЦИЯ РАБОТЫ КЛАССА NUMBER")
    print("=" * 70)

    # Таблица преобразований для популярных чисел
    test_numbers = [
        0, 1, 2, 4, 8, 10, 16, 32, 64, 100, 255, 256, 512, 1024,
        -1, -2, -8, -10, -16, -64, -100, -255, -512
    ]

    print(f"{'Число':>8} {'Восьмеричная':>15} {'Шестнадцатеричная':>18} {'Двоичная':>20}")
    print("-" * 70)

    for num_val in test_numbers:
        num = Number(num_val)
        octal = num.to_octal()
        hexa = num.to_hexadecimal()
        binary = num.to_binary()

        print(f"{num_val:>8} {octal:>15} {hexa:>18} {binary:>20}")


def interactive_demo():
    """Интерактивная демонстрация."""

    print("\n" + "=" * 70)
    print("ИНТЕРАКТИВНАЯ ДЕМОНСТРАЦИЯ")
    print("=" * 70)

    num = Number()

    while True:
        try:
            print("\nТекущее значение числа:", num.get_value())
            print("1 - Установить новое значение")
            print("2 - Показать преобразования")
            print("3 - Сбросить к нулю")
            print("0 - Выход")

            choice = input("\nВыберите действие: ").strip()

            if choice == '0':
                break
            elif choice == '1':
                value = int(input("Введите целое число: "))
                num.set_value(value)
                print(f"Значение установлено: {value}")
            elif choice == '2':
                if num.get_value() == 0:
                    print("Число: 0")
                else:
                    print(f"Число: {num.get_value()}")
                print(f"Восьмеричная: {num.to_octal()}")
                print(f"Шестнадцатеричная: {num.to_hexadecimal()}")
                print(f"Двоичная: {num.to_binary()}")
            elif choice == '3':
                num.set_value(0)
                print("Значение сброшено к 0")
            else:
                print("Неверный выбор!")

        except ValueError:
            print("Ошибка: введите корректное целое число!")
        except TypeError as e:
            print(f"Ошибка: {e}")
        except KeyboardInterrupt:
            print("\nВыход из программы.")
            break


def special_cases_demo():
    """Демонстрация специальных случаев."""

    print("\n" + "=" * 70)
    print("СПЕЦИАЛЬНЫЕ СЛУЧАИ")
    print("=" * 70)

    special_cases = [
        ("Ноль", 0),
        ("Единица", 1),
        ("Минус единица", -1),
        ("Степень двойки", 256),
        ("Максимум байта", 255),
        ("Степень восьмерки", 512),
        ("Степень шестнадцати", 4096),
        ("Большое число", 1000000)
    ]

    for description, value in special_cases:
        num = Number(value)
        print(f"\n{description} ({value}):")
        print(f"  Восьмеричная: {num.to_octal()}")
        print(f"  Шестнадцатеричная: {num.to_hexadecimal()}")
        print(f"  Двоичная: {num.to_binary()}")


if __name__ == "__main__":
    demonstrate_conversions()
    special_cases_demo()
    interactive_demo()