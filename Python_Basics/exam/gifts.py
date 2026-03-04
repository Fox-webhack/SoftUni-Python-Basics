
under_16 =0
adults = 0

money_toys = 0
money_sweaters =0
while True:
    age = input()

    if age == "Christmas":
        break
    if int(age) <= 16:
        under_16 += 1
        money_toys+= 5
    elif int(age) > 16:
        adults += 1
        money_sweaters += 15

print(f"Number of adults: {adults}\nNumber of kids: {under_16}")
print(f"Money for toys: {money_toys}\nMoney for sweaters: {money_sweaters}")