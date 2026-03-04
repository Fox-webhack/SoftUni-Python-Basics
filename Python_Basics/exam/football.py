import math
name = input()
budget = float(input())
beer_bottles= int(input())
chips = int(input())

price_beer = beer_bottles * 1.20
price_chips_one = price_beer * 0.45
price_chips = math.ceil( price_chips_one * chips)
final_price = price_chips + price_beer

if budget >= final_price:
    print(f"{name} bought a snack and has {budget - final_price:.2f} leva left.")
else:
    print(f"{name} needs {final_price - budget:.2f} more leva!")