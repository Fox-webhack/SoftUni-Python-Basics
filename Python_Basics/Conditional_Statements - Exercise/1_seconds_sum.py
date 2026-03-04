import math

time_first = int(input())
time_second = int(input())
time_third = int(input())
total_time = time_third + time_second + time_first
minutes = math.floor(total_time /60)
seconds = math.floor(total_time % 60)

if seconds<10:
    print(f"{minutes}:0{seconds}")
else:
    print(f"{minutes}:{seconds}")