# Studio Access System

bola_count = 0
ade_count = 0
bimbo_count = 0
yemi_count = 0

# Correct list
details = ['bola', 'ade', 'bimbo', 'yemi']

name = input("Enter your name: ").lower()

if name in details:
    print(f"Welcome {name}")

    if name == 'bola':
        bola_count += 1

    elif name == 'ade':
        ade_count += 1

    elif name == 'bimbo':
        bimbo_count += 1

    elif name == 'yemi':
        yemi_count += 1

    print("Access granted.")

else:
    print("Sorry, you are not registered to use the studio.")