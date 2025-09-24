# Задание 1. Создайте класс, содержащий набор целых чисел. В классе должна быть реализована
# следующая функциональность:
# ■ Сумма элементов набора.
# ■ Среднеарифметическое элементов набора.
# ■ Максимум из элементов набора.
# ■ Минимум из элементов набора.
# Протестируйте все возможности созданного класса с помощью модульного тестирования(unittest).

class NumberSet:
    """
    Класс для работы с набором целых чисел.
    """

    def __init__(self, numbers=None):
        """
        Инициализация набора чисел.

        Args:
            numbers: список целых чисел или None для пустого набора
        """
        if numbers is None:
            self.numbers = []
        else:
            self._validate_numbers(numbers)
            self.numbers = numbers.copy()

    def _validate_numbers(self, numbers):
        """Проверяет, что все элементы являются целыми числами."""
        if not all(isinstance(num, int) for num in numbers):
            raise ValueError("Все элементы должны быть целыми числами")

    def add_number(self, number):
        """Добавляет число в набор."""
        if not isinstance(number, int):
            raise ValueError("Число должно быть целым")
        self.numbers.append(number)

    def sum(self):
        """Возвращает сумму всех элементов набора."""
        return sum(self.numbers)

    def average(self):
        """Возвращает среднеарифметическое элементов набора."""
        if not self.numbers:
            return 0
        return self.sum() / len(self.numbers)

    def maximum(self):
        """Возвращает максимальный элемент набора."""
        if not self.numbers:
            return None
        return max(self.numbers)

    def minimum(self):
        """Возвращает минимальный элемент набора."""
        if not self.numbers:
            return None
        return min(self.numbers)

    def __len__(self):
        """Возвращает количество элементов в наборе."""
        return len(self.numbers)

    def __str__(self):
        """Строковое представление набора."""
        return f"NumberSet({self.numbers})"