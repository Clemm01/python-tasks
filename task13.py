# Write a program that takes input of 2 values and adds them.
# The program should only accept numbers and floats only, 
# otherwise display an error “invalid character entered” and take the user to re-enter the inputs .


def add_nums(a, b):
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        print("invalid character entered")
        return None
    return a + b

print(add_nums(0, 0))
