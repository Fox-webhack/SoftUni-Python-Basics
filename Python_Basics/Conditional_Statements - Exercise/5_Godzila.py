budged = float(input())
statist = int (input())
clothes_statist = float(input())

decor = 10/100 * budged

if statist > 150:
    clothes_statist = clothes_statist - clothes_statist * 10/100

sum = clothes_statist*statist + decor

if sum > budged:
    print("Not enough money!")
    print(f"Wingard needs {sum - budged:.2f} leva more.")
elif sum <= budged:
    print("Action!")
    print(f"Wingard starts filming with {budged - sum:.2f} leva left.")