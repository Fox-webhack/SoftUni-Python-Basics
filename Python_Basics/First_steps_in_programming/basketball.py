year_price = int(input())
basketball_shoes = year_price - 40/100 * year_price
basketball_clothes = basketball_shoes - 20/100 * basketball_shoes
basketball_ball = 1/4* basketball_clothes
accessoires = 1/5 * basketball_ball

total = year_price + basketball_shoes+ basketball_clothes+ basketball_ball + accessoires
print(total)