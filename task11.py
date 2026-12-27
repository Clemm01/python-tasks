# Write a program that prints the largest of 4 inputs taken as input from a user.

def find_largest(n1, n2, n3, n4):
    largest = n1
    if n2 > largest:
        largest = n2
    if n3 > largest:
        largest = n3
    if n4 > largest:
        largest = n4
    return largest

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
d = int(input("Enter fourth number: "))

print(f"The largest number is: {find_largest(a, b, c, d)}")