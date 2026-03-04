name =input()
total_grade =0
year = 1
low_grade = 0
excluded = False
while year <=12:
    grade =float(input())

    if grade < 4:
        low_grade +=1
        if low_grade ==2:
            print(f"{name} has been excluded at {year} grade")
            excluded = True
            break
        continue
    year += 1
    total_grade += grade
if not excluded:
    average = total_grade / 12
    print(f"{name} graduated. Average grade: {average:.2f}")
