def add(x, y):
    return x + y

def multiply(a, b):
    return a*b

def subtract(m, n):
    return m - n

def divide(p, q):
    return p/q




quit = False
while(quit == False):
    print("Welcome to the simple calculator!")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Quit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        print("The sum is: ", add(num1, num2))
    elif choice == 2:
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        print("The difference is: ", subtract(num1, num2))
    elif choice == 3:
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        print("The product is: ", multiply(num1, num2))
    elif choice == 4:
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        print("The quotient is: ", divide(num1, num2))
    elif choice == 5:
        quit = True
    else:
        print("Invalid choice. Please try again.")