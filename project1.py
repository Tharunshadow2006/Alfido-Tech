# Function to perform basic arithmetic calculations
def calculator():
    # Display calculator menu
    print("Basic Calculator")
    print("Select operations:")
    print("1. Addition (+)")
    print("2. Subtraction (-)") 
    print("3. Multiplication (*)")
    print("4. Division (/)")
    
    # Get user input for operation choice
    ch=input("Enter choice (1/2/3/4) : ")
    
    # Get the two numbers for calculation
    a=float(input("Enter first number: "))
    b=float(input("Enter second number: "))
    
    # Use match-case statement to perform the selected operation
    match ch:
        case '1':  # Addition
            print(f"{a} + {b} = {a + b}")
        case '2':  # Subtraction
            print(f"{a} - {b} = {a - b}")
        case '3':  # Multiplication
            print(f"{a} * {b} = {a * b}")
        case '4':  # Division
            if b != 0:  # Check for division by zero
                print(f"{a} / {b} = {a / b}")
            else:
                print("Error! Division by zero.")
        case _:  # Default case for invalid input
            print("Invalid input")

    print("Calculation complete.")
    
if __name__ == "__main__":
    calculator()