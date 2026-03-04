number = int(input())

for step in range(number + 1):
    if step % 2 == 0:
        result = 2 ** step
        print(result)
