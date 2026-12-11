"""
Задача 11-08. Сколько простых на отрезке

Напишите функцию count_primes(a, b), которая возвращает количество простых
чисел на отрезке от a до b включительно (a и b могут быть любыми целыми).

Примеры
--------
count_primes(1, 10)   → 4   (2, 3, 5, 7)
count_primes(10, 20)  → 4   (11, 13, 17, 19)
"""


def count_primes(a, b):
    def is_prime(x):
        if x < 2:
            return False
        for i in range(2, int(x ** 0.5) + 1):
            if x % i == 0:
                return False
        return True
    return sum(1 for x in range(a, b + 1) if is_prime(x))

print(count_primes(1, 10))
print(count_primes(10, 20))