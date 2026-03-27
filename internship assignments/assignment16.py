# Decision Tree Example: Should you play outside?

# Input conditions
weather = input("Enter weather (sunny/rainy): ")
temperature = input("Enter temperature (hot/cold): ")

# Decision tree logic
if weather == "sunny":
    if temperature == "hot":
        decision = "Do not play outside"
    else:
        decision = "You can play outside"
elif weather == "rainy":
    decision = "Do not play outside"
else:
    decision = "Invalid input"

# Output
print("\nDecision:", decision)
