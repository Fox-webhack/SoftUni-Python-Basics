not_good_grades = int(input())
not_good_grades_counter =0
counter = 0
total_grade =0
last_problem_solved = ""
while True:
    name =input()
    if name == "Enough":
        print(f"Average score: {total_grade/counter if counter > 0 else 0:.2f}\nNumber of problems: {counter}"
              f"\nLast problem: {last_problem_solved}")
        break

    grade = int(input())
    counter += 1
    total_grade += grade
    last_problem_solved = name
    if grade < 5:
        not_good_grades_counter+=1
    if not_good_grades_counter >= not_good_grades:
        print(f"You need a break, {not_good_grades_counter} poor grades.")
        break