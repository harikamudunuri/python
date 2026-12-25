"""
#Typecasting --> Converting one type to another type
#int -->float,complex,bool
#Every built.in datatype is a built in function...
float -> int
        ->complex
        ->bool
bool ->int
         ->float
         ->complex
complex ->int
                ->float
                ->bool
                """
temp = 5.6
b = int(temp)
print(b)
print(type(b))
c = complex(temp)
print(c)
print(type(c))
d = bool(temp)
print(d)
print(type(d))

is_raining = True
b = int(is_raining)
print(b)
print(type(b))
c = float(is_raining)
print(c)
print(type(c))
d = complex(is_raining)
print(d)
print(type(d))

z = 9+2j
b = int(z.real),int(z.imag)
print(b)
print(type(b))
c = float(z.real),float(z.imag)
print(c)
print(type(c))
d = bool(z)
print(d)
print(type(d))
