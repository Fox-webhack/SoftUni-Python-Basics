climbers = int(input())

counter_Musala = counter_Monblan = counter_Kilimandvaro = counter_k2 = counter_Everest =0
total_people =0
for i in range(climbers):
    people_in_group =int(input())
    total_people +=people_in_group
    if people_in_group <= 5:
        counter_Musala += people_in_group
    elif 6 <= people_in_group <= 12:
        counter_Monblan += people_in_group
    elif 13 <= people_in_group <= 25:
        counter_Kilimandvaro += people_in_group
    elif 26 <= people_in_group <= 40:
        counter_k2 += people_in_group
    elif people_in_group >= 41:
        counter_Everest += people_in_group

print(f"{counter_Musala/total_people * 100 :.2f}%\n{counter_Monblan/total_people*100:.2f}%\n{counter_Kilimandvaro/total_people*100:.2f}%\n"
      f"{counter_k2/total_people*100:.2f}%\n{counter_Everest/total_people*100:.2f}%")