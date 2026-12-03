"""
Задача 11-02. НОК

Напишите функцию lcm(a, b), которая возвращает наименьшее общее кратное,
используя вашу же формулу через НОД: lcm = a * b // gcd(a, b).

Примеры
--------
lcm(4, 6)  → 12
lcm(7, 13) → 91
"""


def lcm(a, b):
    def gcd(x, y):
        while y:
            x, y = y, x % y
        return x
    return a * b // gcd(a, b)
print(lcm(4,6))
print(lcm(7, 13))