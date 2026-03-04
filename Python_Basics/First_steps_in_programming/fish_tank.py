a = int(input())
b = int(input())
c = int(input())
percentage = float(input())

aquarium = a * b * c
aquarium_can_hold = aquarium /1000
aquarium_water = aquarium_can_hold *  (1 -percentage/100)
print(aquarium_water)