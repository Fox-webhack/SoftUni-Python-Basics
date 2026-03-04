temperature = int(input())
time = str(input())

Outfit = ""
Shoes = ""
if time == "Morning":
    if 10 <= temperature <= 18:
        Outfit = "Sweatshirt"
        Shoes = "Sneakers"
    elif 18 < temperature <= 24:
        Outfit = "Shirt"
        Shoes = "Moccasins"

    elif temperature >= 25:
        Outfit = "T-Shirt"
        Shoes = "Sandals"
elif time == "Afternoon":
    if 10 <= temperature <= 18:
        Outfit = "Shirt"
        Shoes = "Moccasins"

    elif 18 < temperature <= 24:
        Outfit = "T-Shirt"
        Shoes = "Sandals"
    elif temperature >= 25:
        Outfit = "Swim Suit"
        Shoes = "Barefoot"

elif time == "Evening":
    Outfit, Shoes = "Shirt", "Moccasins"
print(f"It's {temperature} degrees, get your {Outfit} and {Shoes}.")