product = str(input())
city = str(input())
quantity = float(input())

coffee_price = 0
water_price = 0
beer_price = 0
sweets_price = 0
peanuts_price = 0

if city == "Sofia":
    if product == "coffee":
        coffee_price = 0.5 * quantity
        print(coffee_price)

    elif product == "water":
        water_price = 0.8 * quantity
        print(water_price)

    elif product == "beer":
        beer_price = 1.2 * quantity
        print(beer_price)

    elif product == "sweets":
        sweets_price = 1.45 * quantity
        print(sweets_price)

    elif product == "peanuts":
        peanuts_price = 1.6 * quantity
        print(peanuts_price)

elif city == "Plovdiv":
    if product == "coffee":
        coffee_price = 0.4 * quantity
        print(coffee_price)

    elif product == "water":
        water_price = 0.7 * quantity
        print(water_price)

    elif product == "beer":
        beer_price = 1.15 * quantity
        print(beer_price)

    elif product == "sweets":
        sweets_price = 1.30 * quantity
        print(sweets_price)

    elif product == "peanuts":
        peanuts_price = 1.5 * quantity
        print(peanuts_price)

elif city == "Varna":
    if product == "coffee":
        coffee_price = 0.45 * quantity
        print(coffee_price)

    elif product == "water":
        water_price = 0.7 * quantity
        print(water_price)

    elif product == "beer":
        beer_price = 1.1 * quantity
        print(beer_price)

    elif product == "sweets":
        sweets_price = 1.35 * quantity
        print(sweets_price)

    elif product == "peanuts":
        peanuts_price = 1.55 * quantity
        print(peanuts_price)
