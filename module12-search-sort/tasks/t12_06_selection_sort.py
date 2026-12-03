"""
Задача 12-06. Сортировка выбором

Напишите функцию selection_sort(items), которая возвращает НОВЫЙ
отсортированный список: на каждом шаге ищите минимум в неотсортированном
остатке и ставьте его на место. Встроенные sort/sorted запрещены.

Примеры
--------
selection_sort([3, 1, 2]) → [1, 2, 3]
"""


def selection_sort(items):
    result = items[:]
    n = len(result)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if result[j] < result[min_idx]:
                min_idx = j
        result[i], result[min_idx] = result[min_idx], result[i]
    return result

print(selection_sort([3, 1, 2]))
