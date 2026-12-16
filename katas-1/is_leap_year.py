"""Write a function called is_leap_year that takes a year as a number and returns True if
 it's a leap year, and False otherwise.

A year is a leap year if it's divisible by 4, unless it's also divisible by 100 - in which case it's 
only a leap year if it's also divisible by 400.
"""
def is_leap_year(year):
    if year % 4 == 0 and year % 100 == 0 and year % 400 == 0:
                return True
    
    else:
        return False
print(is_leap_year(1900))   
