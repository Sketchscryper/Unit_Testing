import unittest
from task import NumberSet

class TestNumberSet(unittest.TestCase):
    """
    Тесты для класса NumberSet.
    """

    def setUp(self):
        """Настройка тестовых данных."""
        self.empty_set = NumberSet()
        self.positive_set = NumberSet([1, 2, 3, 4, 5])
        self.negative_set = NumberSet([-5, -3, -1, -2, -4])
        self.mixed_set = NumberSet([-2, 0, 5, -3, 10])
        self.single_set = NumberSet([7])
        self.duplicate_set = NumberSet([2, 2, 2, 2])

    def test_initialization(self):
        """Тест инициализации набора."""
        # Пустой набор
        self.assertEqual(len(self.empty_set), 0)
        self.assertEqual(self.empty_set.numbers, [])

        # Набор с числами
        self.assertEqual(self.positive_set.numbers, [1, 2, 3, 4, 5])

        # Проверка на копирование списка
        original_list = [1, 2, 3]
        set_obj = NumberSet(original_list)
        original_list.append(4)
        self.assertEqual(set_obj.numbers, [1, 2, 3])  # Не должно измениться

    def test_validation(self):
        """Тест валидации входных данных."""
        # Некорректные данные при инициализации
        with self.assertRaises(ValueError):
            NumberSet([1, 2, "3"])

        with self.assertRaises(ValueError):
            NumberSet([1.5, 2, 3])

        # Некорректные данные при добавлении
        with self.assertRaises(ValueError):
            self.empty_set.add_number("not a number")

        with self.assertRaises(ValueError):
            self.empty_set.add_number(3.14)

    def test_add_number(self):
        """Тест добавления чисел."""
        self.empty_set.add_number(10)
        self.assertEqual(self.empty_set.numbers, [10])

        self.empty_set.add_number(-5)
        self.assertEqual(self.empty_set.numbers, [10, -5])

    def test_sum(self):
        """Тест вычисления суммы."""
        # Пустой набор
        self.assertEqual(self.empty_set.sum(), 0)

        # Положительные числа
        self.assertEqual(self.positive_set.sum(), 15)

        # Отрицательные числа
        self.assertEqual(self.negative_set.sum(), -15)

        # Смешанные числа
        self.assertEqual(self.mixed_set.sum(), 10)

        # Один элемент
        self.assertEqual(self.single_set.sum(), 7)

        # Дубликаты
        self.assertEqual(self.duplicate_set.sum(), 8)

    def test_average(self):
        """Тест вычисления среднего арифметического."""
        # Пустой набор
        self.assertEqual(self.empty_set.average(), 0)

        # Положительные числа
        self.assertEqual(self.positive_set.average(), 3.0)

        # Отрицательные числа
        self.assertEqual(self.negative_set.average(), -3.0)

        # Смешанные числа
        self.assertEqual(self.mixed_set.average(), 2.0)

        # Один элемент
        self.assertEqual(self.single_set.average(), 7.0)

        # Дубликаты
        self.assertEqual(self.duplicate_set.average(), 2.0)

    def test_maximum(self):
        """Тест нахождения максимума."""
        # Пустой набор
        self.assertIsNone(self.empty_set.maximum())

        # Положительные числа
        self.assertEqual(self.positive_set.maximum(), 5)

        # Отрицательные числа
        self.assertEqual(self.negative_set.maximum(), -1)

        # Смешанные числа
        self.assertEqual(self.mixed_set.maximum(), 10)

        # Один элемент
        self.assertEqual(self.single_set.maximum(), 7)

        # Дубликаты
        self.assertEqual(self.duplicate_set.maximum(), 2)

    def test_minimum(self):
        """Тест нахождения минимума."""
        # Пустой набор
        self.assertIsNone(self.empty_set.minimum())

        # Положительные числа
        self.assertEqual(self.positive_set.minimum(), 1)

        # Отрицательные числа
        self.assertEqual(self.negative_set.minimum(), -5)

        # Смешанные числа
        self.assertEqual(self.mixed_set.minimum(), -3)

        # Один элемент
        self.assertEqual(self.single_set.minimum(), 7)

        # Дубликаты
        self.assertEqual(self.duplicate_set.minimum(), 2)

    def test_length(self):
        """Тест получения длины набора."""
        self.assertEqual(len(self.empty_set), 0)
        self.assertEqual(len(self.positive_set), 5)
        self.assertEqual(len(self.single_set), 1)

    def test_string_representation(self):
        """Тест строкового представления."""
        self.assertEqual(str(self.empty_set), "NumberSet([])")
        self.assertEqual(str(self.positive_set), "NumberSet([1, 2, 3, 4, 5])")

    def test_combined_operations(self):
        """Тест комбинированных операций."""
        # Создаем пустой набор и добавляем числа
        test_set = NumberSet()
        test_set.add_number(5)
        test_set.add_number(10)
        test_set.add_number(-3)

        # Проверяем все операции
        self.assertEqual(test_set.sum(), 12)
        self.assertAlmostEqual(test_set.average(), 4.0)
        self.assertEqual(test_set.maximum(), 10)
        self.assertEqual(test_set.minimum(), -3)
        self.assertEqual(len(test_set), 3)


if __name__ == '__main__':
    # Запуск тестов
    unittest.main(verbosity=2)