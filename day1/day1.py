"""
Tokens --> Tokens are the building blocks for a script..
keywords,Literals,Identifiers,Punctuators,Variables,Operators...

Keywords --> Keywords are the reserved words in python
There are 35 Keywords in Python,which have their own meaning..
if,else,for,elif,while,True,False,None,Try,and
ALL Keywords are lowercase except True,False,None..

variables --> It is a storage placeholder.it is a namedmemorylocation which holds the value...

we can even use underscore as a variable,we can start with uppercase,lowercase
but we cannot start with a number,we also cannot have spaces in between

name = "harika"
place = "vizag"
batch ="PFS-DA-VSP-010"
age = 9
print(name)
print(place)
print(batch)
print(age)
#print(harika)#it raises syntax error as we didnot close the brace
#print(Batch) #Nameerror as we have given caps -->Python is case-sensitive 
#1batch = 'pfs' #you cannot use symbols
#@batch ='da' #@is a decorator at start problem
email_id =  'harikamudunuri5420.com' #we use underscores to combine multiple variable
print(email_id)
_ = 5 #underscore as a temp variable
print(_)
#True = 45
#print(True)#you cannot use keywords as variables

#multiassignment of variables
a=10
a,b = 'a','codegnan'
#print(a)
#print(b)
#a,b = 15,'codegnan',89 #ValueError
#print(a)
#a,b = b,a;print(a)#(;)is ending things for different statements
#print(b)#swapping
a,b,c,d = 9,4.5,'codegnan',True
print(d)
#a,b,c,d = 9,4.5,'codegnan',true #raises NameError
#print(d)

a,b,c = "codegnan",9,45
print(a)
#Identifiers --> Names given to variables,functions,classes,modules.....
#they also follow the rules of variables...

#literals,punctuators,operators
#literals --> These are the constants assigned to a variables
name = "codegnan"
age = 9
price = 45.54
validation = True
print(price)
print(type(price))#returns the datatype of an object
print(type(validation))
#punctuators --> They help us in storing the data--> [],(),{}
#[] --> Lists,() --> Tuples,{}-->dictionaries and sets

#operators --> operators perform operators over operands
#+,-,*,/,**,% (modulus),//

price = 1250
discount = 0.10
tax = 0.05
final_bill =price*(1-discount)+ (price*(1-discount))*tax
print(final_bill)


#Datatypes --> Built-in-datatypes --> Numeric datatypes,Boolean datatype
#None type,Sequences (collections) --> Strings,Lists,Tuples,Sets,Dictionaries (mapping)
#python by default allows type (Implicit)

#Numeric --> int,float,complex
#integer -->fixed quantities 0-9 --> base10
age = 32
print(age)
print(type(age))

#float --> discount,prices,temp,pressure,humidity...
discount = 0.5
temperature = 33.5
pressure = 1.56
rainfall = 12.5
print(rainfall)
print(type(rainfall))

#complex --> real and imaginary(r+j)
data = 2+i4
print(data)
#so i is not needed we use j0

data = 2+3j
print(data)
print(type(data))

#Boolean --> Va;idations True/False
valid = True
print(valid)
print(type(valid))

#Typecasting --> Converting one type to another type
#int -->float,complex,bool
#Every built.in datatype is a built in function...
age =9
b = float(age)
print(b)
print(type(b))
c=float()
print(c)
d=complex(age)#converting to complex type...
print(d)
e = bool(age) #bool(anything) --> True,bool(nothing) --> False
print(e)
print(type(e))

temp = 5.6
b = int(temp)
print(b)
print(type(b))
c=complex(temp)
print(c)
d=bool(temp)
print(d)
print(type(d))
"""



