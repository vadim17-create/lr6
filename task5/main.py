# Импортируем random (для случайных чисел)
import random

# Создаём список из 25 случайных чисел от -50 до 50
numbers = [random.randint(-50, 50) for _ in range(25)]

# Считаем плюсы
positive_count = sum(1 for num in numbers if num > 0)

# Считаем минусы
negative_count = sum(1 for num in numbers if num < 0)

# Считаем нули
zero_count = sum(1 for num in numbers if num == 0)

# Общее число
total = len(numbers)

# Выводим плюсы и процент
print(f"Плюсов: {positive_count} ({positive_count / total * 100:.1f}%)")

# Выводим минусы и процент
print(f"Минусов: {negative_count} ({negative_count / total * 100:.1f}%)")

# Выводим нули и процент
print(f"Нулей: {zero_count} ({zero_count / total * 100:.1f}%)")

# Самое большое
print(f"Максимум: {max(numbers)}")

# Самое маленькое
print(f"Минимум: {min(numbers)}")

# Весь список
print(f"Числа: {numbers}")
