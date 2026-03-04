record_seconds = float(input())
record_meters = float(input())
speed_Ivan = float(input())

time_Ivan = record_meters * speed_Ivan + record_meters//15*12.5

if time_Ivan< record_seconds:
    print(f"Yes, he succeeded! The new world record is {time_Ivan:.2f} seconds.")
elif time_Ivan >= record_seconds:
    print(f"No, he failed! He was {abs(record_seconds - time_Ivan):.2f} seconds slower.")
