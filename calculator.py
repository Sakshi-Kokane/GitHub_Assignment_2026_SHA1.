# --------------------------------
# New Feature Branch Update
# --------------------------------

print("\nWelcome to the Updated Calculator!")
print("New changes have been added successfully.")
print("This update is made in the feature branch.")

print("\nThe Updated Calculator has been shared successfully!")

print("===== SIMPLE CALCULATOR =====")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\nSelect Operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter your choice (1-4): "))

if choice == 1:
    print("Result:", num1 + num2)

elif choice == 2:
    print("Result:", num1 - num2)

elif choice == 3:
    print("Result:", num1 * num2)

elif choice == 4:
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Cannot divide by zero!")

else:
    print("Invalid choice!")

    # Updated version - demonstrating Git Pull

    # Feature branch - adding a new update
