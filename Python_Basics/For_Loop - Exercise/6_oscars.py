name_actor = input()
points_academy = float(input())
n= int(input())

for step in range (n):
    name = input()
    points_judge = float(input())
    points_academy += points_judge* len(name) /2

    if points_academy > 1250.5:
        break

if points_academy > 1250.5:
    print(f"Congratulations, {name_actor} got a nominee for leading role with {points_academy:.1f}!")
else:
    print(f"Sorry, {name_actor} you need {1250.5 - points_academy:.1f} more!")