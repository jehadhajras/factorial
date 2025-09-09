def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers"
    
    result = 1  # Initialize result to 1
    for i in range(1, n + 1 ):  # Loop from 1 to n
            result *= i  # Multiply current number with the result
    return result

# Get input from user
num = int(input("Enter a number to calculate factorial: "))

# Print the result
print(f"{num}! = {factorial(num)}")


# Method 2 : Using math.factorial

#import math  # Import math module

# Get input from user
#num = int(input("Enter a number: "))

# Print the factorial using the built-in function
#print(f"{num}! = {math.factorial(num)}")


# Method 3 : Using recursion 

# def factorial_recursive(n):
    # if n < 0:
        # return "Factorial is not defined for negative numbers"
    # if n == 0 or n == 1:  # Base case
        # return 1
   # return n * factorial_recursive(n - 1)  # Recursive call

# Get input from user
# num = int(input("Enter a number: "))

# Print the result
# print(f"{num}! = {factorial_recursive(num)}")
