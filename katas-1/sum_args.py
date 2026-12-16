"""
Task:
Write a function called sum_args that accepts any number of arguments and 
adds them together.
If given one argument, it should return that argument. If given no arguments, it should return 0.
"""
"""
*args is a special syntax in Python that allows a function to accept any number of positional arguments.
can we replace *args with a variable name?
Yes, we can replace *args with any variable name we choose, but the convention is to
we can uase *numbers, *values, or any other name that makes sense in the context of the function.
"""


def sum_numbers(*args):
    total = 0
    # what if there is a string among the args
    # thus we should check if the argument is a number before adding it to the total
    for number in args:
        if isinstance(number, (int, float)):
         total += number

    return total


print(sum_numbers(1, 2, 5.9))
print(sum_numbers(5, 10))
print(sum_numbers())
print(sum_numbers(1, 2, 3, "h", 5))
