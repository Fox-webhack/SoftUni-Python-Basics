locations = int(input())

for i in range(locations):
    expectations = float(input())
    days = int(input())
    total_gold =0
    for step in range(days):
        gathered_gold = float(input())
        total_gold += gathered_gold
    average = total_gold /days
    if average >= expectations:
        print(f"Good job! Average gold per day: {average:.2f}.")
    elif average < expectations:
        print(f"You need {expectations - average:.2f} gold.")