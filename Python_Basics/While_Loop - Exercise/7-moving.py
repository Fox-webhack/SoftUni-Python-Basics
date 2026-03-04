a_length = int(input())
b_width = int(input())
h = int(input())
free_space = a_length * b_width * h
box =0
while True:
    data = input()
    if data == "Done":
        print(f"{free_space - box } Cubic meters left.")
        break

    box += int(data)

    if box > free_space:
        print(f"No more free space! You need {box- free_space} Cubic meters more.")
        break