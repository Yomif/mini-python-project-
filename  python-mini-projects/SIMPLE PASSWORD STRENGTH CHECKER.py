# Password Strength Checker

password = input("Enter your password: ")

if len(password) < 5:
    print("Weak password")
elif len(password) <= 8:
    print("Moderate password")
else:
    print("Strong password")