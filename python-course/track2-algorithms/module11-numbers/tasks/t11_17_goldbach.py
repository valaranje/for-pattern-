"""
Задача 11-17 ★. Гипотеза Гольдбаха

Напишите функцию goldbach(n), которая для чётного n ≥ 4 возвращает кортеж
(p, q) двух простых чисел с суммой n; при нескольких вариантах берите
наименьшее p (тогда q наибольшее).

Примеры
--------
goldbach(4)  → (2, 2)
goldbach(10) → (3, 7)
goldbach(26) → (3, 23)
"""


def goldbach(n):
    def is_prime(x):
        if x < 2:
            return False
        for i in range(2, int(x ** 0.5) + 1):
            if x % i == 0:
                return False
        return True
    for p in range(2, n):
        if is_prime(p) and is_prime(n - p):
            return (p, n - p)

print(goldbach(4))
print(goldbach(10))
print(goldbach(26))
