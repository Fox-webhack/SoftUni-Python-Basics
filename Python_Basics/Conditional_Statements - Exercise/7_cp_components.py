budged = float(input())
N = int(input())
M = int(input())
P = int(input())

price_N = N * 250
price_M = 35/100 * price_N *M
price_P = 10/100 * price_N * P
sum_price = price_P + price_M +price_N
if N > M:
    sum_price =sum_price - 15/100*sum_price

if sum_price <= budged:
    print(f"You have {budged- sum_price :.2f} leva left!")
elif budged <= sum_price:
    print(f"Not enough money! You need {sum_price - budged:.2f} leva more!")