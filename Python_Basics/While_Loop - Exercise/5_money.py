money = float(input())

money_coins = round(money * 100)
total_coins = 0
while money_coins > 0:
    if money_coins >=200:
        money_coins -= 200
    elif money_coins >=100:
        money_coins -=100
    elif money_coins >=50:
        money_coins -=50
    elif money_coins >= 20:
        money_coins -=20
    elif money_coins >=10:
        money_coins -=10
    elif money_coins >=5:
        money_coins -=5
    elif money_coins >=2:
        money_coins -=2
    elif money_coins >=1:
        money_coins -=1
    total_coins +=1

print(total_coins)