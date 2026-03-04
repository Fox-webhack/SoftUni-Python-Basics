age = int(input())
washing_machine = float(input())
price_toy = int(input())
money_growth =0
money =0
toys =0
for i in range(1, age +1):
    if i % 2 == 0:
        money_growth += 10
        money += money_growth -1
    else:
        toys+= 1


total_money = toys * price_toy + money
if (total_money>= washing_machine):
    print(f"Yes! {total_money - washing_machine:.2f}")
else:
    print(f"No! {washing_machine - total_money:.2f}")