# usage.py - демонстрация работы класса
from task import NumberSet


def demonstrate_class():
    """Демонстрация работы класса NumberSet."""

    print("Демонстрация работы класса NumberSet")
    print("=" * 50)

    # Пример 1: Простой набор положительных чисел
    print("\n1. Набор положительных чисел:")
    numbers1 = NumberSet([10, 20, 30, 40, 50])
    print(f"Набор: {numbers1}")
    print(f"Сумма: {numbers1.sum()}")
    print(f"Среднее арифметическое: {numbers1.average()}")
    print(f"Максимум: {numbers1.maximum()}")
    print(f"Минимум: {numbers1.minimum()}")

    # Пример 2: Набор с отрицательными числами
    print("\n2. Набор с отрицательными числами:")
    numbers2 = NumberSet([-5, -2, -8, -1])
    print(f"Набор: {numbers2}")
    print(f"Сумма: {numbers2.sum()}")
    print(f"Среднее арифметическое: {numbers2.average()}")
    print(f"Максимум: {numbers2.maximum()}")
    print(f"Минимум: {numbers2.minimum()}")

    # Пример 3: Динамическое добавление чисел
    print("\n3. Динамическое добавление чисел:")
    numbers3 = NumberSet()
    numbers3.add_number(5)
    numbers3.add_number(15)
    numbers3.add_number(-10)
    numbers3.add_number(25)
    print(f"Набор: {numbers3}")
    print(f"Сумма: {numbers3.sum()}")
    print(f"Среднее арифметическое: {numbers3.average():.2f}")
    print(f"Максимум: {numbers3.maximum()}")
    print(f"Минимум: {numbers3.minimum()}")

    # Пример 4: Пустой набор
    print("\n4. Пустой набор:")
    numbers4 = NumberSet()
    print(f"Набор: {numbers4}")
    print(f"Сумма: {numbers4.sum()}")
    print(f"Среднее арифметическое: {numbers4.average()}")
    print(f"Максимум: {numbers4.maximum()}")
    print(f"Минимум: {numbers4.minimum()}")


if __name__ == "__main__":
    demonstrate_class()