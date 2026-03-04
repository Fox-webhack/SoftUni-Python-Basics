day = int(input())
nights = day - 1
room = input()
opinion = input()
price = 0
if room == "room for one person":
    price = 18
elif room == "apartment":
    price =25
elif room == "president apartment":
    price = 35

if day < 10:
    if room == "apartment":
        price -= price * 0.30
    elif room == "president apartment":
        price -= price * 0.1
elif 10 < day < 15:
    if room == "apartment":
        price -= price * 0.35
    elif room == "president apartment":
        price -= price * 0.15
elif day >= 15:
    if room == "apartment":
        price -= price * 0.50
    elif room == "president apartment":
        price -= price * 0.2

final_price = price * nights

if opinion == "positive":
    final_price += final_price * 0.25
elif opinion == "negative":
    final_price -= final_price * 0.1

print(f"{final_price:.2f}")