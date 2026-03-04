points = int(input())
added_points = 0
if points <=100:
    added_points = 5
elif 100 < points <=1000:
    added_points = 20/100 * points
elif points > 1000:
    added_points = 10/100*points
if points % 2 == 0:
    added_points +=1
elif points % 10 ==5:
    added_points += 2
print(added_points)
print(added_points + points)