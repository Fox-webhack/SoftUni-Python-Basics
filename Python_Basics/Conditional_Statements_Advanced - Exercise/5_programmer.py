budged = float(input())
season = str(input())
camp = ""
destination = ""
money_left = 0

if season =="winter" or budged > 1000:
    camp = "Hotel"
else:
    camp = "Camp"
if budged <=100:
    destination = "Bulgaria"
    if season == "summer":
        money_left = budged * 0.3
    elif season == "winter":
        money_left = budged * 0.7
elif budged <= 1000:
    destination = "Balkans"
    if season == "summer":
        money_left = budged * 0.4
    elif season == "winter":
        money_left =  budged * 0.8
elif budged >= 1000:
    destination = "Europe"
    money_left = budged * 0.9
print(f"Somewhere in {destination}\n{camp} - {money_left:.2f}")