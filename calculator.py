# ===================================
# SIMPLE CALCULATOR PROJECT
# ===================================

# Step 1: Define functions for operations

# Function for Addition
def add(a, b):
    return a + b  # The addition of the two numbers


# Function for Subtraction
def subtract(a, b):
    return a - b  # The difference of the two numbers


# Function for Multiplication
def multiply(a, b):
    return a * b  # The product of the two numbers


# Function for Division
def divide(a, b):

    # Checking if second number is zero
    if b == 0:
        return "Error! Cannot divide by zero."

    return a / b  # The division of the two numbers


# ===================================
# Step 2: Simple calculator logic
# ===================================

# Using while loop to execute calculator multiple times
while True:

    # Displaying the menu for the simple calculator
    print("\n===== SIMPLE CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    # Getting user choice of operations
    choice = input("Choose an operation (1-5): ")

    # Getting whether the user wants to quit the program
    if choice == '5':
        print("Exiting the calculator. Goodbye!")
        break  # Exits the while loop

    # Checking if chosen option is valid
    if choice in ['1', '2', '3', '4']:

        try:
            # Getting the first number
            num1 = float(input("Enter first number: "))

            # Getting the second number
            num2 = float(input("Enter second number: "))

            # Performing Addition
            if choice == '1':
                result = add(num1, num2)
                print("Result:", result)

            # Performing Subtraction
            elif choice == '2':
                result = subtract(num1, num2)
                print("Result:", result)

            # Performing Multiplication
            elif choice == '3':
                result = multiply(num1, num2)
                print("Result:", result)

            # Performing Division
            elif choice == '4':
                result = divide(num1, num2)
                print("Result:", result)

        # Invalid input value error handling
        except ValueError:
            print("Invalid input! Enter numbers only.")

    # Invalid selection error handling
    else:
        print("Invalid choice! Choose from 1 to 5.")


# ===================================
# End of Simple Calculator Project
# ===================================