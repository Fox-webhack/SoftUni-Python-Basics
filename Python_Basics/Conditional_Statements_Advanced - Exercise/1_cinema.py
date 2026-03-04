type_film = str(input())
r = int(input())
c = int(input())

income = 0

if type_film == "Premiere":
    income = r * c * 12
    print(f"{income:.2f}\nleva")
elif type_film == "Normal":
    income = r * c * 7.5
    print(f"{income:.2f} \nleva")
elif type_film == "Discount":
    income = r * c * 5
    print(f"{income:.2f}\nleva")
else:
    print("error")