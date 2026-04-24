 #Prompt the user to enter a number and store it in num
num = int(input())
k = num
# Initialize a variable to store the sum of non-zero digits
sum_digits = 0


# Use a while loop to iterate through each digit
while num > 0:
    digit = num % 10  # Get the last digit
    if digit == 0:  # Check if the digit is zero
        num = num // 10  # Remove the last digit from num
        continue  # Skip the rest of the loop for zero digits
    # Add the non-zero digit to the sum
    sum_digits += digit
    num = num // 10  # Remove the last digit from num


# Print the total sum of non-zero digits
print(f"The sum of non-zero digits in {k} is:", sum_digits)