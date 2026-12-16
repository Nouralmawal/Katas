"""
Task:
Write a function called max_and_min that takes a list of numbers and returns the maximum and minimum
numbers in the list as a tuple (max, min). If the list is empty, return
"""
"""
what is tuple in python?
Tuple is one of 4 built-in data types in Python used to store collections of data, the other 3 are List, Set, 
and Dictionary, all with different qualities and usage.
what ir the difference between tuple and list in python?
- List = Mutable (you can change it).
- Tuple = Immutable (you cannot change it after creation).
"""
numbers_list = [3,8,9,6,4,6,4]

def max_and_min(numbers):
    ncmax = 0
    ncmin =0
    if len(numbers) == 0:
        return None
    for number in numbers:
            if number> ncmax:
                ncmax = number
                ncmin= number
            elif number< ncmin:
                ncmin = number
    return ncmax, ncmin
print(max_and_min(numbers_list))



