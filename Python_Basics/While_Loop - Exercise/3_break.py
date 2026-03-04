needed_money = float(input())
owned_money = float(input())

days_counter = 0
spend_counter = 0

while owned_money < needed_money:
    action = input()
    amount = float(input())
    days_counter += 1

    if action == "spend":
        spend_counter += 1
        owned_money -= amount
        if owned_money < 0:
            owned_money = 0

        # Веднага проверяваме дали е прекалила с харченето
        if spend_counter == 5:
            print("You can't save the money.")
            print(f"{days_counter}")
            break

    elif action == "save":
        spend_counter = 0  # Нулираме брояча, защото са последователни дни
        owned_money += amount

# Ако цикълът свърши, защото парите са събрани (а не заради break)
if owned_money >= needed_money:
    print(f"You saved the money for {days_counter} days.")