# Monthly Grocery Budget Tracker
# This program helps a user track how much they spend on groceries in a month
# and compare that total to a monthly grocery budget.
# The user enters their budget and the cost of each grocery trip.
# At the end, the program tells them if they are under, over, or exactly at their budget.

# Print a welcome message that explains the purpose of the program.
print("Welcome to the Monthly Grocery Budget Tracker!")
print("This program will help you see if your monthly grocery spending")
print("is under, over, or exactly at the budget you set.")
print()  # Print a blank line for spacing.

# -----------------------------------------
# Step 1: Get a valid monthly grocery budget
# -----------------------------------------
# We use a loop here to make sure the user enters a valid, positive number.
# If they type something invalid, we show an error and ask again.

while True:
    # Ask the user for their monthly budget as text.
    budget_input = input("Enter your monthly grocery budget in dollars (for example, 200): ")

    try:
        # Try to convert the text input into a floating-point number.
        budget = float(budget_input)

        # Check that the budget is a positive number.
        if budget <= 0:
            print("Budget must be a positive number greater than zero. Please try again.")
            # Use 'continue' to go back to the top of the loop and ask again.
            continue

        # If we reach this point, the budget is valid.
        break  # Exit the loop.

    except ValueError:
        # This code runs if the user did not enter a valid number (for example, they typed letters).
        print("That is not a valid number. Please enter a numeric value for your budget.")

print()  # Another blank line before moving on.

# -----------------------------------------
# Step 2: Get the cost of each grocery trip
# -----------------------------------------
# Now we will ask the user for the cost of each grocery trip.
# The user can type 'done' when they have no more trips to enter.
# We keep a running total of all valid trip costs.

total_spent = 0.0   # This will store the sum of all grocery trips.
trip_number = 1     # This keeps track of which trip we are on (1st, 2nd, 3rd, etc.).

while True:
    # Build the prompt message for this trip.
    prompt = f"Enter the cost of grocery trip #{trip_number}, or type 'done' if you are finished: "
    trip_input = input(prompt)

    # If the user types 'done' (in any combination of uppercase/lowercase), we stop asking for trips.
    if trip_input.lower() == "done":
        break

    # Try to convert the trip input into a number.
    try:
        trip_cost = float(trip_input)

        # Check that the trip cost is not negative.
        if trip_cost < 0:
            print("Cost cannot be negative. Please enter a positive number.")
            # Do not change total_spent or trip_number. Ask again for the same trip.
            continue

        # If we reach here, the trip cost is valid. Add it to the total.
        total_spent += trip_cost
        trip_number += 1  # Move on to the next trip number.

    except ValueError:
        # This code runs if the user typed something that cannot be converted to a number.
        print("That is not a valid number. Please enter a number or type 'done'.")

# -----------------------------------------
# Step 3: Compare total spending to the budget
# -----------------------------------------
# At this point, the user is finished entering trip costs.
# Now we compare the total amount spent to the original budget.

difference = budget - total_spent  # This value may be positive, zero, or negative.

print()  # Print a blank line before the summary.
print("Grocery Budget Summary")
print("----------------------")
print(f"Budget:      ${budget:0.2f}")
print(f"Total spent: ${total_spent:0.2f}")

# -----------------------------------------
# Step 4: Display a final message based on the result
# -----------------------------------------
# We show a different message depending on whether the user is under,
# exactly at, or over their budget.

if difference > 0:
    # The user spent less than the budget.
    print(f"You are ${difference:0.2f} under your grocery budget.")
    print("Nice job staying under your budget this month!")
elif difference == 0:
    # The user spent exactly the budget amount.
    print("You spent exactly your grocery budget.")
    print("Great job hitting your target exactly.")
else:
    # The user spent more than the budget.
    # Use abs() so we display a positive number for the amount over.
    over_amount = abs(difference)
    print(f"You are ${over_amount:0.2f} over your grocery budget.")
    print("You may want to review your grocery trips for next month.")

print()
print("Thank you for using the Monthly Grocery Budget Tracker!")
