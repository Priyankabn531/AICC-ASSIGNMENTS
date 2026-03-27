# Smart Input Program

# Taking user inputs
name = input("Enter your name: ")
age = int(input("Enter your age: "))
hobby = input("Enter your hobby: ")

# Age categorization
if age < 13:
    category = "Child"
elif age < 20:
    category = "Teenager"
elif age < 60:
    category = "Adult"
else:
    category = "Senior Citizen"

# Personalized message
print("\n----- Personalized Message -----")
print("Hello", name + "!")
print("You are classified as:", category)
print("Your hobby is:", hobby)
print("Keep enjoying your hobby and keep learning!")
