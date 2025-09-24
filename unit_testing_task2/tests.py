import unittest
from task import Number

class TestNumber(unittest.TestCase):
    """
    Тесты для класса Number.
    """

    def setUp(self):
        """Настройка тестовых данных."""
        self.zero = Number(0)
        self.positive_small = Number(10)
        self.positive_medium = Number(255)
        self.positive_large = Number(1024)
        self.negative_small = Number(-10)
        self.negative_medium = Number(-255)
        self.negative_large = Number(-1024)
        self.positive_one = Number(1)
        self.negative_one = Number(-1)

    def test_initialization(self):
        """Тест инициализации числа."""
        # Инициализация по умолчанию
        default_num = Number()
        self.assertEqual(default_num.get_value(), 0)

        # Инициализация с положительным числом
        self.assertEqual(self.positive_small.get_value(), 10)

        # Инициализация с отрицательным числом
        self.assertEqual(self.negative_small.get_value(), -10)

        # Инициализация с нулем
        self.assertEqual(self.zero.get_value(), 0)

    def test_set_value(self):
        """Тест установки значения."""
        num = Number()

        # Установка положительного числа
        num.set_value(42)
        self.assertEqual(num.get_value(), 42)

        # Установка отрицательного числа
        num.set_value(-42)
        self.assertEqual(num.get_value(), -42)

        # Установка нуля
        num.set_value(0)
        self.assertEqual(num.get_value(), 0)

        # Установка большого числа
        num.set_value(1000000)
        self.assertEqual(num.get_value(), 1000000)

    def test_set_value_validation(self):
        """Тест валидации при установке значения."""
        num = Number()

        # Некорректные типы данных
        with self.assertRaises(TypeError):
            num.set_value("10")

        with self.assertRaises(TypeError):
            num.set_value(10.5)

        with self.assertRaises(TypeError):
            num.set_value([10])

        with self.assertRaises(TypeError):
            num.set_value(None)

        with self.assertRaises(TypeError):
            num.set_value("abc")

    def test_get_value(self):
        """Тест получения значения."""
        # Проверка различных значений
        self.assertEqual(self.zero.get_value(), 0)
        self.assertEqual(self.positive_small.get_value(), 10)
        self.assertEqual(self.positive_medium.get_value(), 255)
        self.assertEqual(self.negative_small.get_value(), -10)
        self.assertEqual(self.negative_medium.get_value(), -255)
        self.assertEqual(self.positive_one.get_value(), 1)
        self.assertEqual(self.negative_one.get_value(), -1)

    def test_to_octal_positive(self):
        """Тест перевода положительных чисел в восьмеричную систему."""
        # Ноль
        self.assertEqual(self.zero.to_octal(), "0")

        # Положительные числа
        self.assertEqual(Number(1).to_octal(), "1")
        self.assertEqual(Number(7).to_octal(), "7")
        self.assertEqual(Number(8).to_octal(), "10")
        self.assertEqual(Number(10).to_octal(), "12")
        self.assertEqual(Number(64).to_octal(), "100")
        self.assertEqual(Number(255).to_octal(), "377")
        self.assertEqual(Number(512).to_octal(), "1000")
        self.assertEqual(Number(1000).to_octal(), "1750")

    def test_to_octal_negative(self):
        """Тест перевода отрицательных чисел в восьмеричную систему."""
        # Отрицательные числа
        self.assertEqual(Number(-1).to_octal(), "-1")
        self.assertEqual(Number(-7).to_octal(), "-7")
        self.assertEqual(Number(-8).to_octal(), "-10")
        self.assertEqual(Number(-10).to_octal(), "-12")
        self.assertEqual(Number(-64).to_octal(), "-100")
        self.assertEqual(Number(-255).to_octal(), "-377")
        self.assertEqual(Number(-512).to_octal(), "-1000")

    def test_to_hexadecimal_positive(self):
        """Тест перевода положительных чисел в шестнадцатеричную систему."""
        # Ноль
        self.assertEqual(self.zero.to_hexadecimal(), "0")

        # Положительные числа
        self.assertEqual(Number(1).to_hexadecimal(), "1")
        self.assertEqual(Number(10).to_hexadecimal(), "A")
        self.assertEqual(Number(15).to_hexadecimal(), "F")
        self.assertEqual(Number(16).to_hexadecimal(), "10")
        self.assertEqual(Number(255).to_hexadecimal(), "FF")
        self.assertEqual(Number(256).to_hexadecimal(), "100")
        self.assertEqual(Number(4096).to_hexadecimal(), "1000")
        self.assertEqual(Number(65535).to_hexadecimal(), "FFFF")

    def test_to_hexadecimal_negative(self):
        """Тест перевода отрицательных чисел в шестнадцатеричную систему."""
        # Отрицательные числа
        self.assertEqual(Number(-1).to_hexadecimal(), "-1")
        self.assertEqual(Number(-10).to_hexadecimal(), "-A")
        self.assertEqual(Number(-15).to_hexadecimal(), "-F")
        self.assertEqual(Number(-16).to_hexadecimal(), "-10")
        self.assertEqual(Number(-255).to_hexadecimal(), "-FF")
        self.assertEqual(Number(-256).to_hexadecimal(), "-100")
        self.assertEqual(Number(-4096).to_hexadecimal(), "-1000")

    def test_to_binary_positive(self):
        """Тест перевода положительных чисел в двоичную систему."""
        # Ноль
        self.assertEqual(self.zero.to_binary(), "0")

        # Положительные числа
        self.assertEqual(Number(1).to_binary(), "1")
        self.assertEqual(Number(2).to_binary(), "10")
        self.assertEqual(Number(3).to_binary(), "11")
        self.assertEqual(Number(4).to_binary(), "100")
        self.assertEqual(Number(5).to_binary(), "101")
        self.assertEqual(Number(10).to_binary(), "1010")
        self.assertEqual(Number(255).to_binary(), "11111111")
        self.assertEqual(Number(256).to_binary(), "100000000")
        self.assertEqual(Number(1024).to_binary(), "10000000000")

    def test_to_binary_negative(self):
        """Тест перевода отрицательных чисел в двоичную систему."""
        # Отрицательные числа
        self.assertEqual(Number(-1).to_binary(), "-1")
        self.assertEqual(Number(-2).to_binary(), "-10")
        self.assertEqual(Number(-3).to_binary(), "-11")
        self.assertEqual(Number(-4).to_binary(), "-100")
        self.assertEqual(Number(-5).to_binary(), "-101")
        self.assertEqual(Number(-10).to_binary(), "-1010")
        self.assertEqual(Number(-255).to_binary(), "-11111111")
        self.assertEqual(Number(-256).to_binary(), "-100000000")

    def test_string_representation(self):
        """Тест строкового представления."""
        self.assertEqual(str(Number(10)), "Number(10)")
        self.assertEqual(str(Number(0)), "Number(0)")
        self.assertEqual(str(Number(-10)), "Number(-10)")

        self.assertEqual(repr(Number(10)), "Number(value=10)")
        self.assertEqual(repr(Number(-5)), "Number(value=-5)")

    def test_consistency(self):
        """Тест согласованности операций."""
        test_values = [0, 1, 2, 8, 10, 16, 100, 255, 256, -1, -8, -16, -100, -255]

        for value in test_values:
            num = Number(value)

            # Проверяем, что значение сохраняется
            self.assertEqual(num.get_value(), value)

            # Проверяем преобразования
            octal = num.to_octal()
            hexa = num.to_hexadecimal()
            binary = num.to_binary()

            # Проверяем, что результаты не пустые
            self.assertIsNotNone(octal)
            self.assertIsNotNone(hexa)
            self.assertIsNotNone(binary)

            # Проверяем, что это строки
            self.assertIsInstance(octal, str)
            self.assertIsInstance(hexa, str)
            self.assertIsInstance(binary, str)

            # Для положительных чисел проверяем отсутствие лишних символов
            if value >= 0:
                self.assertFalse(octal.startswith('-'))
                self.assertFalse(hexa.startswith('-'))
                self.assertFalse(binary.startswith('-'))
            else:
                self.assertTrue(octal.startswith('-'))
                self.assertTrue(hexa.startswith('-'))
                self.assertTrue(binary.startswith('-'))

    def test_edge_cases(self):
        """Тест граничных случаев."""
        # Большие числа
        large_num = Number(10 ** 6)
        self.assertEqual(large_num.get_value(), 1000000)

        # Проверяем преобразования для больших чисел
        large_octal = large_num.to_octal()
        large_hex = large_num.to_hexadecimal()
        large_bin = large_num.to_binary()

        self.assertIsInstance(large_octal, str)
        self.assertIsInstance(large_hex, str)
        self.assertIsInstance(large_bin, str)

        # Проверяем, что преобразования не вызывают исключений
        try:
            Number(-10 ** 6).to_octal()
            Number(-10 ** 6).to_hexadecimal()
            Number(-10 ** 6).to_binary()
        except Exception as e:
            self.fail(f"Преобразование больших отрицательных чисел вызвало исключение: {e}")

    def test_sequential_operations(self):
        """Тест последовательных операций."""
        num = Number()

        # Последовательное изменение значения и проверка преобразований
        test_sequence = [0, 1, 10, 100, 255, -255, -10, -1, 0]

        for value in test_sequence:
            num.set_value(value)
            self.assertEqual(num.get_value(), value)

            # Проверяем преобразования
            octal = num.to_octal()
            hexa = num.to_hexadecimal()
            binary = num.to_binary()

            # Базовые проверки
            self.assertIsInstance(octal, str)
            self.assertIsInstance(hexa, str)
            self.assertIsInstance(binary, str)

            if value == 0:
                self.assertEqual(octal, "0")
                self.assertEqual(hexa, "0")
                self.assertEqual(binary, "0")


if __name__ == '__main__':
    # Запуск тестов с подробным выводом
    unittest.main(verbosity=2)