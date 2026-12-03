"""
Задача 11-06. Все делители

Напишите функцию divisors(n), которая возвращает список всех делителей
числа n ≥ 1 по возрастанию.

Примеры
--------
divisors(12) → [1, 2, 3, 4, 6, 12]
divisors(7)  → [1, 7]
"""


def divisors(n):
    return [i for i in range(1, n + 1) if n % i == 0]

print(divisors(12))
print(divisors(7))