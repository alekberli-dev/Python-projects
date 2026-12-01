import secrets

pass_library = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%&*?"
pass_length = int(input("Enter a password length that you want: "))

password = ""


for pas in range(pass_length):
    password += secrets.choice(pass_library)




print(password)