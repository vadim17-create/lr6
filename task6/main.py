# Импортируем random
import random
# Создаём список из 20 случайных чисел от -10 до 10
numbers = [random.randint(-10, 10) for _ in range(20)]
# Пустой список для пар
unique_combos = []
# Множество для проверки (чтобы не повторять)
seen = set()
# Проходим по каждому числу (первый в паре)
for i in range(len(numbers)):
    # Проходим по числам после i (второй в паре)
    for j in range(i + 1, len(numbers)):
        # Создаём пару
        pair = (numbers[i], numbers[j])
        # Сортируем пару (чтобы (1,2) и (2,1) были одинаковыми)
        sorted_pair = tuple(sorted(pair))
        # Если такой пары ещё нет
        if sorted_pair not in seen:
            # Добавляем в seen
            seen.add(sorted_pair)
            # Добавляем пару в список
            unique_combos.append(pair)
# Выводим пары
print("Уникальные пары:")
for combo in unique_combos:
    print(combo)
# Спрашиваем число для сравнения
threshold = int(input("Введи число: "))
# Считаем пары, где сумма меньше числа
count = sum(1 for pair in unique_combos if sum(pair) < threshold)
# Выводим счёт
print(f"Пар с суммой < {threshold}: {count}")
# Выводим числа
print(f"Числа: {numbers}")
