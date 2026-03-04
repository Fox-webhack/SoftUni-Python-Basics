import math

games = int(input())
points_1 =int(input())
points=0
W =0
for i in range(games):
    rank = input()
    if rank == "W":
        points+= 2000
        W += 1
    elif rank == "F":
        points += 1200
    elif rank == "SF":
        points += 720


points_average = math.floor(points /games)
procent_won = W/ games *100
print(f"Final points: {points_1 + points}\nAverage points: {points_average}\n{procent_won:.2f}%")