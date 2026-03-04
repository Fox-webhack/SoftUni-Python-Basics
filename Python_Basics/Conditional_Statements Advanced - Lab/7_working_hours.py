hours = float(input())
day = str(input())

if day in ["Monday", "Tuesday", "Wednesday", "Thursday" , "Friday", "Saturday"] and 10<= hours <= 18:
    print("open")
else:
    print("closed")