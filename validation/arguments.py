#Check if all values can be cast to floats, except booleans.
#Suits ints, floats, coercible strings, etc.
#Returns new float list
def toFloats(values:list[float]):
    if any(isinstance(val, bool) for val in values):
        raise TypeError("Booleans cannot be converted to floats for the purpose of this tool.")
    return [float(val) for val in values]


