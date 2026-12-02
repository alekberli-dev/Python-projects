print("---Unit Converter---")


while True:
    _from = None
    _to = None
    measure = 0
    option = input("Choose an option 'Length/Temperature/Weight': ")
    if option == "Length":
        _from = input("Choose a unit to convert from 'km/m/cm': ")
        _to = input("Choose the unit to convert to  'km/m/cm': ")
        try:
            measure = float(input("Enter amount of measurement: "))
        except ValueError:
            print("Enter a valid number! ")
        if _from == "km" and _to == "m":
            m = measure * 1000
            print(f"Amount is: {m}")
        elif _from == "km" and _to == "cm":
            cm = measure * 100000
            print(f"Amount is: {cm}")
        elif _from == "m" and _to == "km":
            km = measure * 0.001
            print(f"Amount is: {km}")
        elif _from == "m" and _to == "cm":
            cm = measure * 100
            print(f"Amount is: {cm}")
        elif _from == "cm" and _to == "km":
            km = measure * 0.00001
            print(f"Amount is: {km}")
        elif _from == "cm" and _to == "m":
            m = measure * 0.01
            print(f"Amount is: {m}")
        elif _from == "km" and _to == "km" or _from == "cm" and _to == "cm" or _from == "m" and _to == "m":
            print("This will be equal the same that you entered. ")
        else:
            print("Enter km/m/cm. ")