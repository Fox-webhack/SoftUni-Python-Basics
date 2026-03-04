length = int(input())
width = int(input())

cake = length * width

while True:
    taken_cake = input()

    if taken_cake == "STOP":
        print(f"{cake} pieces are left.")
        break
    if cake < int(taken_cake):
        print(f"No more cake left! You need {int(taken_cake) - cake} pieces more.")
        break

    cake -= int(taken_cake)