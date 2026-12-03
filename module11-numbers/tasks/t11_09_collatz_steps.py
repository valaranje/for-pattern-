"""
Задача 11-09. Шаги Коллатца

Напишите функцию collatz_steps(n), которая возвращает, за сколько шагов
последовательность Коллатца достигает единицы. Правило: чётное n → n / 2,
нечётное → 3n + 1. Для n = 1 шагов 0.

Примеры
--------
collatz_steps(1)  → 0
collatz_steps(6)  → 8   (6→3→10→5→16→8→4→2→1)
collatz_steps(27) → 111
"""


def collatz_steps(n):
    steps = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        steps += 1
    return steps

print(collatz_steps(1))
print(collatz_steps(6))
print(collatz_steps(27))
