def sum_digits(number):
    total = 0

    for digit in str(number):
        if digit.isdigit():
            total += int(digit)

    return total


print(sum_digits(33))      # 6
print(sum_digits(10.5))    # 6
print(sum_digits(123.45))  # 15