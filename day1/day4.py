'''
Numeric datatypes--> int,float,complex
boolean-->True/False
#boolean-->validation and checking cases
password = True
print(type(password))
#convert the above case-->other types-->int,float,complex
a=int(password)
print(a)
print(type(a))
b = float(password)
c = complex(password)
print(b,c)
d = bool(password)
print(d)

#int,float,bool,complex can perform arthimetic operations
#print(2+3.5+True+35+2+5j)
print(2+3.5+True-35+2+5j)

print(True*45)
print(False*0+35)
#Follow BODMAS --> Brackets,Division,Multiplication,Addition,Subtraction
'''
#Sequence Types--> Lists,Strings,Tuples,Sets,FrozenSets,Mapping (Dict)
#Sequence is a collection of objects (same/different)
#Lists-->A list is a Mutable,Ordered,Indexed,Heterogeneous Sequence type
#we will enclose it in square brackets,we sep by commas
subjects = ['Python',1.5,'Mysql',1.5,'Aptitude']
#print(subjects)
#print(type(subjects))
#print(len(subjects))#len() which returns the no.of items in a collection
#print(subjects[0])#indexing starts at 0 and ends at len(obj)-1
#print(subjects[3])
#Mutable -->we can modify the elements in the collection
#subjects[0] = "FastAPI"
#print(subjects)

#Typecasting for above lists -->int,float,complex,bool

#a = int(subjects)
#print(a)
#b = float(subjects)
#c = complex(subjects)
'''d = bool(subjects)
print(d)
e = bool([])
print(e)
'''

#Strings--> Sequence of Unicode characters,where we use single,double
#Strings are Indexed,Ordered,Immutable sequence
#name ='Codegnan'
#place = 'vizag'
'''
#place[3]='saketh'  #immutable-->we cannot modify
#print(name)
#print(type(name))
#print(len(name))
#print(name[2])
'''
id = '190'
#print(id)
#print(type(id))
#print(len(id))
#print(id[1])
'''
#print(int('190'))
#print(float('19.1'))
#print(bool(id))
#print(int('1234'))#conversion of numeric string
c='12.45'
d = float(c)
print(d)
print(type(d))
e=[1,2,4]
f =str(e)
print(f)
print(len(f))#every char is mapping into index
'''
#Tuples-->It is an indexed,Ordered,Immutable sequence,we use parenthasis)
#to denote the data..
data = (1,2.5,'codegnan')
#print(data)
#print(type(data))
#print(len(data))
#print(data[1])
#data[1]='saketh' #it raises TypeError
#convert to int,float,bool,str,list
#print(float(data))
#print(bool(data))
#print(str(data))
#print(list[1])
f = str(data)
print(f)
print(bool(data))
print(str(data))
print(list(data))


