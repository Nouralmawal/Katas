"""
Task:
Write a function called are_ordered that takes a list of numbers and returns True if all
the numbers are in ascending order, and False if they are not.
"""

nums_list = [1, 5, 10, 14, 112]

def are_ordered(numbers):
    is_ordered = False
    for i in range(len(numbers)-1):
            if numbers[i]<numbers[i+1]:
                is_ordered = True
            elif numbers[i]>numbers[i+1]:
                is_ordered = False
    return is_ordered

    
print(are_ordered(nums_list))