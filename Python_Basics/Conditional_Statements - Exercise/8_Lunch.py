import math

name = str(input())
time_episode  = int(input())
time_break = int(input())

time_for_lunch = 1/8 * time_break
time_for_rest = 1/4 * time_break
final_time = time_break - ( time_for_lunch + time_for_rest )

if time_episode <= final_time:
    print(f"You have enough time to watch {name} and left with {math.ceil(final_time - time_episode)} minutes free time.")
elif final_time < time_episode:
    print(f"You don't have enough time to watch {name}, you need {math.ceil(time_episode - final_time) } more minutes.")