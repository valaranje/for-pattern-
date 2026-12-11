"""
Задача 12-14. K-й по величине

Напишите функцию kth_smallest(items, k), которая возвращает k-й наименьший
элемент списка (k от 1). Список целиком не сортируйте и sorted не вызывайте:
k раз извлекайте минимум из копии списка.

Примеры
--------
kth_smallest([7, 1, 5, 3], 2)  → 3
kth_smallest([9, 2], 1)        → 2
"""


def kth_smallest(items, k):
    copy = items[:]
    for _ in range(k):
        min_idx = 0
        for i in range(1, len(copy)):
            if copy[i] < copy[min_idx]:
                min_idx = i
        value = copy.pop(min_idx)
    return value

print(kth_smallest([7, 1, 5, 3], 2))
print(kth_smallest([9, 2], 1))
