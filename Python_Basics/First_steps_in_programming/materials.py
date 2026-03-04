pen = int(input())
markers = int(input())
liters_clean_agent = int(input())
discount = int(input())

pen = pen * 5.80
markers = markers * 7.20
liters_clean_agent = liters_clean_agent * 1.20
sum = pen + markers + liters_clean_agent
final_price = sum - (discount * sum /100)
print(final_price)
