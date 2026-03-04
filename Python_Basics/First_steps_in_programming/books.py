from math import floor
number_of_pages = int(input())
pages_for_hour =int(input())
number_of_days = int(input())
daily_read =  number_of_pages /  pages_for_hour /number_of_days
print(floor(daily_read))


