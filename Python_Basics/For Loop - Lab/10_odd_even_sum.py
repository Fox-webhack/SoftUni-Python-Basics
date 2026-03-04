n =int(input())

sum_even =0
sum_odd = 0

for step in range(n):
    number = int(input())

    if step  % 2 ==0:
        sum_even += number
    else:
        sum_odd +=number

diff = abs(sum_odd - sum_even)
if sum_odd == sum_even:
    print(f"Yes\nSum = {sum_odd}" )
else:
    print(f"No\nDiff = {diff}")