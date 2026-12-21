# Write a program that lets the user input a password. Give them only 4 attempts to check the passwords entered against “admin@123”. 
# If the password is correct access is granted. 
# After you show them a message , the account is blocked.

attempts = 4

def check_pwd(pwd):
    global attempts
    if pwd == "admin@123":
        print("Access granted")
    else:
        print("Access denied")
        attempts -= 1
        if attempts > 0:
            print(f"You have {attempts} attempts left.")
            pwd = input("Please enter your password: ")
            check_pwd(pwd)
        else:
            print("Your account is blocked.")

    return check_pwd

pwd = check_pwd(input("Please enter your password: "))