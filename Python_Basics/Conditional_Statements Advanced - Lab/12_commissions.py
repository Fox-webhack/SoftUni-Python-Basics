city = str(input())
sell = float(input())

if city == "Sofia":
    if 0 <= sell <= 500:
        print(f"{5/100 * sell :.2f}")
    elif 500<sell <= 1000:
        print(f"{7/100 * sell :.2f}")
    elif 1000 < sell <= 10000:
        print(f"{8/100 * sell:.2f}")
    elif sell > 1000:
        print(f"{12/100 * sell:.2f}")
    else:
        print("error")
elif city == "Varna":
    if 0 <= sell <= 500:
        print(f"{4.5/100 * sell:.2f}")
    elif 500<sell <= 1000:
        print(f"{7.5/100 * sell:.2f}")
    elif 1000 < sell <= 10000:
        print(f"{10/100 * sell:.2f}")
    elif sell > 1000:
        print(f"{13/100 * sell:.2f}")
    else:
        print("error")
elif city == "Plovdiv":
    if 0 <= sell <= 500:
        print(f"{5.5/100 * sell:.2f}")
    elif 500<sell <= 1000:
        print(f"{8/100 * sell:.2f}")
    elif 1000 < sell <= 10000:
        print(f"{12/100 * sell:.2f}")
    elif sell > 1000:
        print(f"{14.5/100* sell:.2f}")
    else:
        print("error")
else:
    print("error")