steps_goal =10000
step_counter =0
data =0
while True:
    steps = input()


    if steps == "Going home":
        steps_to_home = int(input())
        data += steps_to_home
        if steps_to_home + data > steps_goal:
            print(f"Goal reached! Good job!\n{data - steps_goal} steps over the goal!")
            break
        else:
            print(f"{steps_goal- data} more steps to reach goal.")
            break
    data += int(steps)
    if data >= steps_goal:
        print(f"Goal reached! Good job!\n{data - steps_goal} steps over the goal!")
        break