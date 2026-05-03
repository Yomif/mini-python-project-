# Access Control System

username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "1234":
    print("Login successful. Welcome Admin!")

elif username == "user" and password == "0000":
    print("Login successful. Welcome User!")

else:
    print("Access denied. Invalid credentials.")