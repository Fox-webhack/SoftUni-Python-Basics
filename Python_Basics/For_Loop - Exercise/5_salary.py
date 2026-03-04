n = int(input())
salary = int(input())
for i in range(n):
    site = input()

    if site == "Facebook":
        salary -= 150
    elif site == "Instagram":
        salary -=100
    elif site == "Reddit":
        salary -= 50
    else:
        pass
    if salary <= 0:
        break



if salary <=0:
    print("\nYou have lost your salary.")
else:
    print(salary)