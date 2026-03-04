
page = float(input())
hard_page = float(input())
discount = int(input())
disainer = float(input())
team_discount = int(input())

price = page * 899 + hard_page*2
price_disconted_shop = price - price * discount/100
disainer_price = price_disconted_shop + disainer
final_price = disainer_price - disainer_price* team_discount/100

print(f"Avtonom should pay {final_price:.2f} BGN.")