'''
#Sets,FrozenSets and Mapping (Dictionaries)

#Sets -->A Set is a Unique collection of similar or dissimilar elements
#We use set() to create a set..when we start inserting the elements -->{}
#by seperating commas.a Set id sn unordered collection,Mutable,unidexed

data = set()
print(data)
print(len(data))
print(type(data))
data = set({1,3,4,5,2,3,4})
print(data)
print(len(data))
subjects = {'Python','Aptitude','SQL',1.5,135}
print(subjects)
print(type(subjects))
#TypeCasting--> set --> int,float,bool,str,list,tuple...
#b = int(data)
#print(b)
c = bool(data)
d = str(complex(float(int(bool(set())))))
print(d)
print(type(d))

f = list({1,4,5,6,4,5})
print(f)
print(len(f))

g = tuple({1,2,3,4,1,2})
print(g)
print(len(g))

h = str({1,3,4,5})
print(g)
print(len(g))


#FrozenSet --> FrozenSets are immutable,Unindexed,Unordered,Unique
g = frozenset((1,3,4,5,4,5))
print(g)
print(type(g))
print(len(g))

#Typecasting of a FrozenSet --> bool,str,set,list,tuple...
h = set(g)
print(h)
print(type(h))

g = set(g)
print(g)
print(bool(g))

#Mapping objects(Dictionaries) -->Ordered,Mutable collection,we have
#key-value pairs,keys must be unique they are indexed by keys

user = {'id':'CGVI0299',
              'name':'Harry',
              'batch':'pfs-vsp-010',
               'place':'Vizag',
               'branch':'Codegnan',}
print(user)
print(len(user))
print(user['name'],user['branch'])
#Typecasting for dictionary -->bool,set,list,tuple,str,frozenset...
'''
#Comments --> Single line comments --> #
#Multi line comments (Doc strings) --> triple single qoutes

#operators --> operators perform operations over operands
#Arthimetic operators --> +,-,*,/(Float Division),//(Flooring Division)
#%(Modulus),**(Exponential)
#Comparison operators
#Assignment operators
#Logical operators --> and,or,not
#Identity operators -->is,is not
#Membership operators --> in,not in
#Bitwise operators
price = 45
quantity = 2
print(price*quantity)
print(price/2) #result is always float
print(price//2)#return result in integer
print(price%2)#return remainder
print(price**2)
