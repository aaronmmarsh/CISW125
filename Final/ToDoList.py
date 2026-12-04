todo_list = [ ]

while True:
    option = input("Add or Remove or Export? A/R/E: ").upper()

    if option == "A":
        try:                                                            #https://www.youtube.com/watch?v=vvKMxsee5uo learned about try and except
            num = int(input("How many items would you like to add? "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if num > 0:
            add = input("What would you like to add? (Put a comma between each entry) ")
            items = [item.strip() for item in add.split(",") if item.strip()]

            for item in items[:num]:
                todo_list.append(item)

        print(todo_list)

    elif option == "R":
        if not todo_list:
            print("The to-do list is empty.")
            continue

        print(todo_list)
        remove = input("Enter the item number or item text to remove: ").strip()
        try:
            index = int(remove) - 1
            if 0 <= index < len(todo_list):
                todo_list.pop(index)
            else:
                print("That item number is not valid.")
        except ValueError:
            if remove in todo_list:
                todo_list.remove(remove)
            else:
                print("That item is not in the list.")

        print(todo_list)
    
    elif option == "E":
        
        with open("Final/todo.txt", "w") as file:
            for item in sorted(todo_list):
                file.write(item + "\n")
        print("Saved to todo.txt!")
    else:
        print("Please enter A, R, or E.")