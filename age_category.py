# age_category.py
# Day 10: Python control structures – Age Category Assignment

# Ask the user for their name
name = input("Enter your name: ")

# Ask the user for their age
try:
    age = int(input("Enter your age: "))
except ValueError:
    print("Invalid input! Please enter a whole number for age.")
    exit()

# Determine the category using if-elif-else
if 0 <= age <= 12:
    category = "Child"
elif 13 <= age <= 19:
    category = "Teen"
elif 20 <= age <= 59:
    category = "Adult"
elif age >= 60:
    category = "Senior"
else:
    category = "Invalid age"

# Print formatted summary
print("\n--- Age Category Result ---")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Category: {category}")
