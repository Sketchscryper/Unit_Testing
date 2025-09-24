# Задание 2. Создайте класс для числа. В классе должна быть реализована следующая
# функциональность:
# ■ Запись и чтение значения.
# ■ Перевод числа в восьмеричную систему исчисления.
# ■ Перевод числа в шестнадцатеричную систему исчисления.
# ■ Перевод числа в двоичную систему исчисления.
# Протестируйте все возможности созданного класса с помощью модульного тестирования(unittest).

class Number:
    """
    Класс для работы с числами и перевода между системами счисления.
    """

    def __init__(self, value=0):
        """
        Инициализация числа.

        Args:
            value: целое число (по умолчанию 0)
        """
        self.set_value(value)

    def set_value(self, value):
        """
        Установка значения числа.

        Args:
            value: целое число

        Raises:
            TypeError: если значение не является целым числом
        """
        if not isinstance(value, int):
            raise TypeError("Значение должно быть целым числом")
        self._value = value

    def get_value(self):
        """
        Получение значения числа.

        Returns:
            int: текущее значение числа
        """
        return self._value

    def to_octal(self):
        """
        Перевод числа в восьмеричную систему счисления.

        Returns:
            str: число в восьмеричной системе
        """
        if self._value == 0:
            return "0"

        num = abs(self._value)
        octal_digits = []

        while num > 0:
            octal_digits.append(str(num % 8))
            num //= 8

        result = ''.join(reversed(octal_digits))
        return result if self._value >= 0 else "-" + result

    def to_hexadecimal(self):
        """
        Перевод числа в шестнадцатеричную систему счисления.

        Returns:
            str: число в шестнадцатеричной системе (в верхнем регистре)
        """
        if self._value == 0:
            return "0"

        num = abs(self._value)
        hex_digits = []
        hex_map = "0123456789ABCDEF"

        while num > 0:
            hex_digits.append(hex_map[num % 16])
            num //= 16

        result = ''.join(reversed(hex_digits))
        return result if self._value >= 0 else "-" + result

    def to_binary(self):
        """
        Перевод числа в двоичную систему счисления.

        Returns:
            str: число в двоичной системе
        """
        if self._value == 0:
            return "0"

        num = abs(self._value)
        binary_digits = []

        while num > 0:
            binary_digits.append(str(num % 2))
            num //= 2

        result = ''.join(reversed(binary_digits))
        return result if self._value >= 0 else "-" + result

    def __str__(self):
        """Строковое представление числа."""
        return f"Number({self._value})"

    def __repr__(self):
        """Представление для отладки."""
        return f"Number(value={self._value})"