"""
Задача 12-12. Сколько обменов сделает пузырёк

Напишите функцию swap_count(items), которая возвращает, сколько обменов
соседних элементов выполнит пузырьковая сортировка данного списка.
Это число инверсий: пар (i, j), где i < j, а items[i] > items[j].

Примеры
--------
swap_count([1, 2, 3]) → 0
swap_count([3, 2, 1]) → 3
swap_count([3, 1, 2]) → 2
"""


def swap_count(items):
    result = items[:]
    count = 0
    n = len(result)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                count += 1
    return count

print(swap_count([1, 2, 3]))
print(swap_count([3, 2, 1]))
print(swap_count([3, 1, 2]))
