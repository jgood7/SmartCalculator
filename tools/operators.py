from validation import arguments
from decimal import Decimal,ROUND_HALF_UP
def add(first:float|int, second:float|int)->float:
    """Add two numbers and return their sum"""
    first,second = arguments.toFloats([first,second])
    return first+second

def subtract(first:float|int, second:float|int)->float:
    """Subtract two numbers and return their difference"""
    first,second = arguments.toFloats([first,second])
    return first-second

def multiply(first:float|int, second:float|int)->float:
    """Multiply two numbers and return their product"""
    first,second = arguments.toFloats([first,second])
    return first*second

def divide(first:float|int, second:float|int)->float:
    """Divide two numbers and return their quotient"""
    first,second = arguments.toFloats([first,second])
    if second==0:
        raise ZeroDivisionError("Cannot divide by zero")
    return first/second

def round_number(value:str, precision:str):
    """Round a number to the nearest figure based on precision.
    The order of the 1 in the precision value is the place to round to.
    For decimals, write precision as a decimal like 0.1.
    For whole numbers 10 or higher, write precision as a power of 10 like 1E1
    If unspecified, if there is a decimal, round to the nearest whole number with precision 1. Otherwise, round up one place value if a whole number. Ones to tens, etc."""
    value = Decimal(value)
    result = value.quantize(
        Decimal(precision),
        rounding=ROUND_HALF_UP
    ).__float__()
    if result.is_integer():
        return int(result)
    return result