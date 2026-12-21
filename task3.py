# Write a program which gets a phone number from a form input or terminal. Validates the phone number by checking if it starts with +254.. or 07.. or 7… or 254.. or 01... or  1.. Convert the number to start with +254… 
# e.g if a user enters “0712345678”, the program should display “+254712345678”
# e.g if a user enters “0112345678”, the program should display “+254112345678”
# e.g if a user enters “712345678”, the program should display “+254712345678”

phone = input("Please key in your phone number: ")

def num_verify(phone):
    if phone.startswith("+254"):
        return True
    elif phone.startswith("07"):
        return True
    elif phone.startswith("7"):
        return True
    elif phone.startswith("01"):
        return True
    elif phone.startswith("1"):
        return True
    else:
        return False

if num_verify(phone):
    if phone.startswith("+254"):
        print(f"Your phone number is {phone}")
    elif phone.startswith("07"):
        print(f"Your phone number is +254{phone[1:]}")
    elif phone.startswith("7"):
        print(f"Your phone number is +254{phone}")
    elif phone.startswith("01"):
        print(f"Your phone number is +254{phone[1:]}")
    elif phone.startswith("1"):
        print(f"Your phone number is +254{phone}")