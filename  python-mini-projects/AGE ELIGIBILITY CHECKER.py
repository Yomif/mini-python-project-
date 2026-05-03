# Age Eligibility Checker

age = int(input("Enter your age: "))

if age < 18:
    print("Sorry, you are not eligible.")

elif 18 <= age <= 25:
    print("Congrats! You are eligible. Go to room 312 for registration.")

elif 26 <= age <= 45:
    print("Congrats! You are eligible. Go to room 314 for registration.")

else:
    print("We are sorry, you are above the eligible age.")