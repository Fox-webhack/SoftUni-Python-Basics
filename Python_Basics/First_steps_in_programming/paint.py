nylon = int(input())
paint = int(input())
agent = int(input())
hours = int(input())

total_nylon = (nylon + 2) * 1.50
total_paint = (paint + paint * 10/100) * 14.5
total_agent = agent * 5
total_sum = total_agent + total_paint + total_nylon + 0.4
workres_hours = hours * 30/100 * total_sum
final_price= total_sum + workres_hours
print(final_price)