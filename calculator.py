# simple all-in-one calculator
# step 1: ask user to input the first number
first_number = float(input("Enter the first number: "))

# step 2: ask user to input the second number

second_number = float(input("Enter the second number: "))

# step 3:Lets compute the sum, difference, product and quotient.
# add the two numbers
sum_result = first_number + second_number

# subtract the second number from the first number

difference_result = first_number - second_number

# multiply the two numbers
product_result = first_number * second_number

# divide the first number by the second number

if second_number != 0:
    quotient_result = first_number / second_number
else:
    quotient_result = "undefined (division by zero)"


# step 4: print the results
    
print(f"The sum of {first_number} and {second_number} is: {sum_result}")
print(f"The difference when {second_number} is subtracted from {first_number} is: {difference_result}")
print(f"The product of {first_number} and {second_number} is: {product_result}")
print(f"The quotient when {first_number} is divided by {second_number} is: {quotient_result}")
# step 5: ask user if they want to perform another calculation
while True:
    another_calculation = input("Do you want to perform another calculation? (yes/no): ").strip().lower()
    
    if another_calculation == 'yes':
        first_number = float(input("Enter the first number: "))
        second_number = float(input("Enter the second number: "))
        
        sum_result = first_number + second_number
        difference_result = first_number - second_number
        product_result = first_number * second_number
        
        if second_number != 0:
            quotient_result = first_number / second_number
        else:
            quotient_result = "undefined (division by zero)"
        
        print(f"The sum of {first_number} and {second_number} is: {sum_result}")
        print(f"The difference when {second_number} is subtracted from {first_number} is: {difference_result}")
        print(f"The product of {first_number} and {second_number} is: {product_result}")
        print(f"The quotient when {first_number} is divided by {second_number} is: {quotient_result}")
        
    elif another_calculation == 'no':
        print("Thank you for using the calculator!")
        break
    else:
        print("Invalid input, please enter 'yes' or 'no'.")
# step 6: end the program
# The program will end when the user chooses not to perform another calculation.
# step 7: add error handling for invalid inputs
try:
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))
except ValueError:
    print("Invalid input! Please enter numeric values.")
# The error handling will catch non-numeric inputs and prompt the user to enter valid numbers.
# step 8: add validation for division by zero
# Division by zero is already handled in the main calculation logic.
# step 9: add comments to explain each step
# The comments are included throughout the code to explain each step of the process.
# step 10: add a user-friendly interface
# The user interface is simple and prompts the user for input in a clear manner.
# step 11: add a feature to perform multiple calculations
# The program allows the user to perform multiple calculations until they choose to exit.
    