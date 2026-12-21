# Write a program which accepts email as form input or from terminal. Validate the email by checking if it's a valid email. 
# Hint: Check if it contains an “@” symbol and “.” symbol.
def validate_email(email):
    if "@" in email and "." in email:
        return True
    else:
        return False

email = input("Please enter your email: ")
if validate_email(email):
    print(f"Your email, {email}, is valid.")
else:
    print(f"Your email, {email}, is not valid.")