n = int(input())

sum_numbers_right = 0
sum_numbers_left =0
for step in range (n):
    number = int(input())
    sum_numbers_right += number

for step in range (n):
    number = int(input())
    sum_numbers_left += number

if sum_numbers_right == sum_numbers_left:
    print(f"Yes, sum = {sum_numbers_right} ")
else:
    diff = abs(sum_numbers_right - sum_numbers_left)
    print(f"No, diff = {diff}")