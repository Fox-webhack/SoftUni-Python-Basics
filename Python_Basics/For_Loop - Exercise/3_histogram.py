n = int(input())

under_200 = 0
between_200_399 = 0
between_400_599 = 0
between_600_799 =0
bigger_than_800 = 0
number_count = 0
for i in range (n):
    number = int(input())
    if number < 200:
        under_200+=1
    elif 200<= number <=399:
        between_200_399 +=1
    elif 400<= number <=599:
        between_400_599+=1
    elif 600<= number <= 799:
        between_600_799 += 1
    elif number >= 800:
        bigger_than_800 +=1
    number_count += 1

print(f"{under_200/number_count * 100:.2f}%\n{between_200_399/number_count * 100:.2f}%\n{between_400_599/number_count * 100:.2f}%"
      f"\n{between_600_799/number_count * 100:.2f}%\n{bigger_than_800/number_count* 100:.2f}%")