def addition():
    first = int(input("First number: "))
    second = int(input("Second number: "))
    result = first + second
    print(first, "+", second, "=", result)

answer = input("Add two numbers? (yes/no): ")
if answer == "yes":
    addition()
else:
    print("Program exiting")