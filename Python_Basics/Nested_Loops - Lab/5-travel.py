
while True:
    destination = input()
    if destination == "End":
        break
    budget = float(input())
    collect_money =0
    while budget> collect_money:
        saving = float(input())
        collect_money += saving
    print(f"Going to {destination}!")



