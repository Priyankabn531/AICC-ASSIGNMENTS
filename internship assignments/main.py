import re
import bcrypt
import getpass

# Function to check password strength
def check_password_strength(password):

    if len(password) < 8:
        return False, "Password must be at least 8 characters long"

    if not re.search("[A-Z]", password):
        return False, "Password must contain at least one uppercase letter"

    if not re.search("[a-z]", password):
        return False, "Password must contain at least one lowercase letter"

    if not re.search("[0-9]", password):
        return False, "Password must contain at least one digit"

    if not re.search("[@#$%^&*!]", password):
        return False, "Password must contain at least one special character"

    return True, "Strong password"


# User registration
def register():

    print("\n----- USER REGISTRATION -----")

    while True:
        password = getpass.getpass("Create a strong password: ")

        valid, message = check_password_strength(password)
        print(message)

        if valid:
            hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
            return hashed


# User login
def login(stored_password):

    print("\n----- USER LOGIN -----")

    attempts = 3

    while attempts > 0:

        password = getpass.getpass("Enter password: ")

        if bcrypt.checkpw(password.encode(), stored_password):
            print("Access Granted")
            return

        else:
            attempts -= 1
            print("Incorrect password. Attempts left:", attempts)

    print("Account locked")


# Main program
def main():

    stored_password = register()
    login(stored_password)


if __name__ == "__main__":
    main()
