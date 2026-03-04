budged = int(input())
season = str(input())
fisherman = int(input())
price = 0


if season == "Spring":
    price = 3000
elif season in ["Summer", "Autumn"]:
    price =4200
elif season == "Winter":
    price = 2600

if fisherman <=6:
    price -= price*10/100
elif 7<= fisherman <= 11:
    price -= price * 15/100
elif fisherman >= 12:
    price -= price * 25/100

if fisherman % 2 == 0 and season != "Autumn":
    price -= price * 5/100

if budged >= price:
    print(f"Yes! You have {budged - price :.2f} leva left.")
elif price > budged:
    print(f"Not enough money! You need {price - budged :.2f} leva.")