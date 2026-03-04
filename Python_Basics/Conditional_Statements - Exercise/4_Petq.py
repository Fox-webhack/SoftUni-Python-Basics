price = float(input())
puzzle = int(input())
dolls= int(input())
bear= int(input())
minions = int(input())
trucks = int(input())

puzzle_final= puzzle * 2.60
dolls_final = dolls * 3
bear_final =bear * 4.10
minions_final = minions * 8.20
trucks_final = trucks * 2

sum = puzzle + dolls + bear +minions + trucks
final_price_toys = puzzle_final + dolls_final + bear_final + minions_final + trucks_final

if sum >= 50:
    final_price_toys -= 25/100 * final_price_toys

final_price = final_price_toys - 10/100*final_price_toys

if final_price >=price:
    print(f"Yes! {(final_price-price):.2f} lv left.")
else:
    print(f"Not enough money! {(price - final_price):.2f} lv needed.")