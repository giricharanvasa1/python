#sets and dictonarys 
# sets are unodered  (not odered)
#where as dictionarys are ordered (version  3.6)and either dictionary where 3.7 where oderedd 
#sets are the collection of uniuqe elements 
# in set we use to represent {}
a ={10,20,30,40}
print(a)
print(type(a))
# sets are mutable ( they can be modifed futher )
#sets does not support indexing
#sets can contain diffferent data types 
#they are unodered adn does not allow dulpication

a={10,20,30,30,40,50,30.3,'charan'}
print(type(a))# here 30 can priint one time as it does not allow dulipcations 
print(a) 
a.add(88)
#t=chain
#a.add(t)
print(a)
#print(a[0]) # error as indexing is not allowed 
a.remove(20) # here we used 20 insted of indexing becaues sets does not support indexing 
print(a)
# dicard() removes an element;no eroor if absent
a.discard(100)
print(a) 

for x in a:
    print(x)

c=10
print(type(c))

#dictionaries
b={'name':'charan','age':21,'marks':98.2,'marks2':100}
print(type(b))
print(b.get('age'))

student = {
    "name": "Charan",
    "age": 18,
    "branch": "Cyber Security"
}
student["college"] = "ANITS"
student["age"] =19
print(student)


