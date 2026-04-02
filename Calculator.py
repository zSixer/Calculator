def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    return a/b

print("Basic Calculator")
while True:
    number1 = int(input("Enter a first number:"))
    number2 = int(input("Enter a second number:"))
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    choice = int(input("Enter your choice:"))
    if choice == 1:
        print(add(number1,number2))
    elif choice == 2:
        print(subtract(number1,number2))
    elif choice == 3:
        print(multiply(number1,number2))
    elif choice == 4:
        print(divide(number1,number2))
