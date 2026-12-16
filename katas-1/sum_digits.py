


"""
task: 
Write a function called sum_digits that takes a number (not necessarily an integer) and returns the total of its digits.
"""

def sum_digits(number):
    total = 0

    for digit in str(number):
        #The isdigit() method returns True if all the characters are digits, otherwise False.
        #In Python, .isdigit() is a string method, so it works on strings, not directly on integers or floats.
        #print("123".isdigit())      # True
        #print("123abc".isdigit())   # False
        if digit.isdigit():
            total += int(digit)

    return total


print(sum_digits(33))      # 6
print(sum_digits(10.5))    # 6
print(sum_digits(123.45))  # 15