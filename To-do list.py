tasks = []


print("To-do List:")


while True:

    print("1.Check list")
    print("2.Add")
    print("3.Remove")
    print("4.Clear list")
    print("5.Quit")

    user_input = input("Choose 1/2/3/4/5: ")
    if user_input == "1":
        if len(tasks) == 0:
            print("The list is empty")
        else:
            for i in range(len(tasks)):
                print(i + 1, tasks[i])
        print()
    elif user_input == "2":
        user_input_append = input("Enter a task: ")
        if user_input_append == "":
            print("Enter something!")
        else:
            tasks.append(user_input_append)
    elif user_input == "3":
        if len(tasks) == 0:
            print("The list is empty")
        else:
            print(tasks)
            remove_task = int(input("Choose in a right order to remove: "))
            if remove_task > len(tasks) or remove_task <= 0:
                print(f"Enter in a right order to remove a task({len(tasks)})")
            else:
                remove_task -= 1
                tasks.pop(remove_task)
    elif user_input == "4":
        if len(tasks) == 0:
            print("Your list is already emtpy")
        else:
            tasks.clear()
    elif user_input == "5": 
        break
    else:
        print("Enter a valid number from 1 to 4!")

while True:
    user_save_answer = input("do you want to save this file? y/n: ")
    if user_save_answer == 'n':
        print()
        break
    elif user_save_answer == 'y':
        file = open('todosaver/todo.txt', 'w')
        file.write(str(tasks))
        file.close()
        break
    else:
        print('you should enter y or n')