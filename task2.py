# Prompt the user for a number either on a form input or the terminal. Depending on whether the number is even or odd, display  either “odd” or “even” to the user.
#  Hint: how does an even / odd number react differently when divided by 2?
# Extras:
# If the number is a multiple of 4, print out “divisible by 4”.


def num_check(num):
    if num % 2 == 0:
        print(f"Your number, {num}, is even")
        if num % 4 == 0:
                print(f"Your number, {num}, is divisible by 4")
    else:
        print(f"Your number, {num}, is odd")

    return num_check

check_num = int(input("Type in your number: "))
num_check(check_num)