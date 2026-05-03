# Multiplication Table Generator

number = int(input("Enter a number: "))

print("\nMultiplication Table for", number)

for i in range(1, 50):
    print(number, "x", i, "=", number * i)