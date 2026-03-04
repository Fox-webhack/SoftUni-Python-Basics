a_param = int(input())
b_param = int(input())
magic = int(input())

found = False
counter = 0
for a in range( a_param , b_param+1):
    for b in range(a_param , b_param+1):
        counter += 1
        if a +b == magic:
            print(f"Combination N:{counter} ({a} + {b} = {magic})")
            found = True
            break

    if found == True:
        break

if not found:
    print(f"{counter} combinations - neither equals {magic}")