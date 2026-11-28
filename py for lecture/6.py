check = float(input('Какая сумма Вашего заказа?'))

tip = check*0.18
tax = check*0.25
ost = check-tip-tax

print (f'Налог= {tax:.2f}')
print (f'Чаевые= {tip:.2f}')
print (f'Прибыль= {ost:.2f}')