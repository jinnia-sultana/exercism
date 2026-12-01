def square(number):
    if number<1 or number>64:
        raise ValueError("square must be between 1 and 64")
    number_of_grains= 2**(number-1)
    return number_of_grains

def total():
    total_grain=0
    for i in range(1,65):
        total_grain=square(i)+total_grain
    return total_grain
