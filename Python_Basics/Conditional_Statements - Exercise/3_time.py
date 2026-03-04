hour = int(input())
minutes = int(input())

sum_minutes = hour* 60 + minutes + 15
real_hours =sum_minutes  // 60
real_minutes = sum_minutes % 60

if real_hours >= 24:
    real_hours = 0

print(f"{real_hours}:{real_minutes:02d}")