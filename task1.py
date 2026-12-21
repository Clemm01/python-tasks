# Write a program that prompts the user to enter the base and height of a triangle and returns its area.

def tri_area (b, h):
    area = 0.5 * b * h
    return area

# tri_1 = tri_area (42, 12)
# print(f"The area is {tri_1}")

# tri_2 = tri_area (24, 18)
# print(f"The area is {tri_2}")

b = int(input("Enter the base of your triangle: "))
h = int(input("Enter the height of your triangle: "))
print(f"Your area is {tri_area(b, h)}")