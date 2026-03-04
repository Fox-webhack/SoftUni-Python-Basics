country = input()
souvenirs = input()
number_souvenirs = int(input())
souvenirs_name = ""
country_name =""
price = 0
valid_stock = True
valid_country = True
if country == "Argentina":
    country_name = "Argentina"
    if souvenirs == "flags":
        price = 3.25 * number_souvenirs
        souvenirs_name = "flags"
    elif souvenirs == "caps":
        price = 7.20 * number_souvenirs
        souvenirs_name = "caps"
    elif souvenirs == "posters":
        price = 5.10  * number_souvenirs
        souvenirs_name = "posters"
    elif souvenirs == "stickers":
        price = 1.25 * number_souvenirs
        souvenirs_name = "stickers"
    else:
        valid_stock = False
elif country == "Brazil":
    country_name = "Brazil"
    if souvenirs == "flags":
        price = 4.20 * number_souvenirs
        souvenirs_name = "flags"
    elif souvenirs == "caps":
        price = 8.50 * number_souvenirs
        souvenirs_name = "caps"
    elif souvenirs == "posters":
        price = 5.35 * number_souvenirs
        souvenirs_name = "posters"
    elif souvenirs == "stickers":
        price = 1.20 * number_souvenirs
        souvenirs_name = "stickers"
    else:
        valid_stock = False
elif country == "Croatia":
    country_name = "Croatia"
    if souvenirs == "flags":
        price = 2.75 * number_souvenirs
        souvenirs_name = "flags"
    elif souvenirs == "caps":
        price = 6.90 * number_souvenirs
        souvenirs_name = "caps"
    elif souvenirs == "posters":
        price = 4.95 * number_souvenirs
        souvenirs_name = "posters"
    elif souvenirs == "stickers":
        price = 1.10 * number_souvenirs
        souvenirs_name = "stickers"
    else:
        valid_stock = False
elif country == "Denmark":
    country_name = "Denmark"
    if souvenirs == "flags":
        price = 3.10 * number_souvenirs
        souvenirs_name = "flags"
    elif souvenirs == "caps":
        price = 6.50 * number_souvenirs
        souvenirs_name = "caps"
    elif souvenirs == "posters":
        price = 4.80 * number_souvenirs
        souvenirs_name = "posters"
    elif souvenirs == "stickers":
        price = 0.90 * number_souvenirs
        souvenirs_name = "stickers"
    else:
        valid_stock = False
else:
    valid_country = False

if valid_country and valid_stock:
    print(f"Pepi bought {number_souvenirs} {souvenirs_name} of {country_name} for {price:.2f} lv.")
elif valid_country == False:
    print("Invalid country!")
elif valid_stock == False:
    print("Invalid stock!")