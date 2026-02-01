import math

def find_product_math_prod(numbers):
    return math.prod(numbers)

# Example usage:
my_list = [2, 3, 5, 10]
result = find_product_math_prod(my_list)
print(f"The product of the numbers is: {result}") # Output: The product of the numbers is: 300

from functools import reduce
import operator

def find_product_reduce(numbers):
    # operator.mul is equivalent to the multiplication function (a * b)
    return reduce(operator.mul, numbers)

# Example usage:
my_list = [2, 3, 5, 10]
result = find_product_reduce(my_list)
print(f"The product of the numbers is: {result}") # Output: The product of the numbers is: 300