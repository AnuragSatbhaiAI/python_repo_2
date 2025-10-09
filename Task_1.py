'''

Task 1: Check if a Number is Even or Odd
Problem Statement:  Write a Python program that:
1. 	Takes an integer input from the user.
2. 	Checks whether the number is even or odd using an if-else statement.
3. 	Displays the result accordingly.

'''

num = int(input("Enter a number : "))

if num == 0:
    print("You entered Zero...")

elif num % 2 == 0:
    print(num," is an even number.")

else:
    print(num," is an odd number.")


'''
OUTPUT

Enter a number : 10
10  is an even number.

Enter a number : 7
7  is an odd number.

Enter a number : 0
You entered Zero...
'''