chicken = int(input())
fish = int(input())
vegan = int(input())

total_chicken = chicken * 10.35
total_fish = fish *  12.40
total_vegan = vegan * 8.15

total = total_vegan + total_fish +total_chicken
total_price_desert = total * 20/100
price = total_price_desert +total +2.50
print(price)