numbers_list = [4, 8, 3, 9, 5]

def max_and_min(numbers):
    ncmax = 0
    ncmin =100000000000000000000
    for number in numbers:
            if number> ncmax:
                ncmax = number
               # ncmin= number
            elif number< ncmin:
                ncmin = number
    return ncmax, ncmin
print(max_and_min(numbers_list))



