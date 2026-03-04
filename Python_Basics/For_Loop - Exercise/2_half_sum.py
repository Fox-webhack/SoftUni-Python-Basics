import sys
n =int(input())

max_numbers = 0
sum_numbers = 0
max_number = -sys.maxsize
for i in range(n):
    number = int(input())

    if number > max_numbers:
        max_numbers = number
    sum_numbers += number

diff = abs(max_numbers - (sum_numbers-max_numbers))
if max_numbers ==sum_numbers -max_numbers:
    print(f"Yes\nSum = {max_numbers}")
else:
    print(f"No\nDiff = {diff}")