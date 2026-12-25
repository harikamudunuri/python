"""
# Typecasting --> Converting one type to another type
# Every built-in datatype is a built-in function...

# float -> int
#        -> complex
#        -> bool

# bool -> int
#       -> float
#       -> complex

# complex -> int
#          -> float
#          -> bool
"""
#float
distance = 8.9
x = int(distance)
print(x)
print(type(x))

y = complex(distance)
print(y)
print(type(y))

z = bool(distance)
print(z)
print(type(z))

#bool
is_valid = False
x = int(is_valid)
print(x)
print(type(x))

y = float(is_valid)
print(y)
print(type(y))

z = complex(is_valid)
print(z)
print(type(z))

#complex
number = 6 + 5j
x = int(number.real)
print(x)
print(type(x))

y = float(number.real)
print(y)
print(type(y))

z = bool(number)
print(z)
print(type(z))
