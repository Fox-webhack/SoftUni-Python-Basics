hour_exam = int(input())
minute_exam = int(input())
hour_arrive = int(input())
minute_arrive = int(input())

time_exam = hour_exam * 60 + minute_exam
time_arrive = hour_arrive * 60 + minute_arrive
diff = time_exam - time_arrive

hours = abs(diff) // 60
minutes = abs(diff) % 60

if diff > 30:
    print("Early")
    if hours > 0:
        print(f"{hours}:{minutes:02d} hours before the start")
    else:
        print(f"{minutes} minutes before the start")
elif diff >= 0:
    print("On time")
    if diff > 0:
        print(f"{minutes} minutes before the start")
else:
    print("Late")
    diff = abs(diff)
    if hours > 0:
        print(f"{hours}:{minutes:02d} hours after the start")
    else:
        print(f"{minutes} minutes after the start")
