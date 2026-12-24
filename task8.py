# Write a program called stars. It should prompt the user for a number, and it should print the number of stars till the number entered.
# Example If rows is 5, it should print the following:
# nums = range(0, 9)
# for i in nums:
#     print('*' * i)

def stars(num):
    for i in range(1, num + 1):
        print('*' * i)


star_printer = stars(int(input("Type in your number: ")))