total_sum = 0

while True:
    entry = input()

    if entry == "NoMoreMoney":
        break

    amount = float(entry)

    if amount < 0:
        print("Invalid operation!")
        break

    print(f"Increase: {amount:.2f}")
    total_sum += amount

print(f"Total: {total_sum:.2f}")