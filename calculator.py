while True:

    number1 = float(input("Enter a number: "))
    number2 = float(input("Enter another number: "))
    operation = input("Enter operation(+ - * /): ")

    if operation == "+":
        print(number1 + number2)
    elif operation == "-":
        print(number1 - number2)
    elif operation == "*":
        print(number1 * number2)
    elif operation == "/":
        if number2 != 0:
            print(number1 / number2)
        else:
            print("You can't divide by zero!")
    else:
        print("Operation not supported")

    quest2 =  input("Do you want to calculate another number? (y/n): ")
    if quest2 == "y":
        continue
    else:
        break