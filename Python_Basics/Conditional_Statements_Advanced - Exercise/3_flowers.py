flowers = str(input())
number_flowers = int(input())
budget = int(input())

price = 0

if flowers == "Roses":
    price = number_flowers * 5
    if number_flowers >80:
        price = price - 10/100 * price
elif flowers == "Dahlias":
    price = number_flowers * 3.80
    if number_flowers >90:
        price = price - 15/100 * price
elif flowers == "Tulips":
    price = number_flowers * 2.80
    if number_flowers >80:
        price = price - 15/100 * price
elif flowers =="Narcissus":
    price = number_flowers * 3
    if number_flowers < 120:
        price = price + 15/100 * price
elif flowers =="Gladiolus":
    price = number_flowers * 2.5
    if number_flowers <80:
        price = price + 20/100 * price

if budget >= price:
    print(f"Hey, you have a great garden with {number_flowers} {flowers} and {budget - price :.2f} leva left.")
else:
    print(f"Not enough money, you need {price - budget:.2f} leva more.")