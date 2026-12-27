# Write a program that takes the email and password as input from a user and checks if they are equal to “admin@mail.com” and password is “Admin@123” , if so then print  “Login is Successful” and if not print “Invalid username or password”. ONLY accept 3 tries after which it notifies you that you have been blocked.

def login_system():
    correct_email = "admin@mail.com"
    correct_password = "Admin@123"
    max_tries = 3
    attempts = 0

    while attempts < max_tries:
        email = input("Enter email: ")
        password = input("Enter password: ")

        if email == correct_email and password == correct_password:
            return "Login is Successful"
        else:
            attempts += 1
            remaining = max_tries - attempts
            print("Invalid username or password")
            if remaining > 0:
                print(f"You have {remaining} attempt(s) left.")

    return "You have been blocked."


print(login_system())