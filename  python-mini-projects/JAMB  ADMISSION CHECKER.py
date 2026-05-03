# JAMB Eligibility Checker

name = input("Enter your name: ")
print("Welcome,", name)

school = input("Enter your school: ")

jamb_math = int(input("Enter your JAMB score for Math: "))
jamb_english = int(input("Enter your JAMB score for English: "))
jamb_biology = int(input("Enter your JAMB score for Biology: "))

total = jamb_math + jamb_english + jamb_biology

print("Total Score:", total)

if total >= 200:
    print("Congratulations", name, "- You are eligible for POST UTME.")
else:
    print("Sorry", name, "- You are NOT eligible for POST UTME.")