"""
Задача 11-10. Число Армстронга

Напишите функцию armstrong(n), которая возвращает True, если n равно сумме
своих цифр, возведённых в степень, равную количеству цифр
(153 = 1³ + 5³ + 3³).

Примеры
--------
armstrong(153)  → True
armstrong(9474) → True
armstrong(10)   → False
"""


def armstrong(n):
    digits = str(n)
    power = len(digits)
    return n == sum(int(d) ** power for d in digits)

print(armstrong(153))
print(armstrong(9474))
print(armstrong(10))
