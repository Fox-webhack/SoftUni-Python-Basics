import math
shapes = str(input())

if shapes == "square":
    side_1 =  float(input())
    S = side_1 *side_1
elif shapes == "rectangle":
    side_1 =  float(input())
    side_2 = float(input())
    S = side_1 * side_2;
elif shapes == "circle":
    side_circle = float(input())
    S = math.pi * side_circle * side_circle
elif shapes == "triangle":
    side_1 = float(input())
    h = float(input())
    S = side_1 * h /2
print(f"{S:.3f}")