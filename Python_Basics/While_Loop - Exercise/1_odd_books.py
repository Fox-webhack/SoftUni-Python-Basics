name_book = input()
counter = 0

while True:
    check_book = input()

    if check_book == name_book:
        print(f"You checked {counter} books and found it.")
        break
    if check_book =="No More Books":
        print(f"The book you search is not here!\nYou checked {counter} books.")
        break
    counter +=1