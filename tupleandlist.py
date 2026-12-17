#A List is a collection of items stored in a single variable.We use square brackets []. list
#A Tuple is also a collection of items stored in a single variable.But we use parentheses ().


#list 
#uses []
a =[1,2,3,'charan']
print(type(a)) # list is mutable (means it can be changeable)

# tuple 
#uses()
b=(1,2,3.5,'charan')
print(type(b)) # tuple is not mutable (means not changeable)

#indexing can be uses acroos any concepts 

print(a[0])
print(b[2])

#slicing we can see in strings!
print(a[0:3]) # excpeted output as a is list [answer]
print(b[0:3]) # excpeted output as b is tuple (answer) so

a = [10, 20, 30]

a[1] = 100

print(a)
100 in a 


a = [10, 20, 30, 40]

a.insert(2, 100)

print(a) 


#pop  list can be mutlable 
b =[10,20,30,40]
x=b.pop()
print(x)
print(b)
# here by default pop() removes the last element
# pop () function is used to remove an element from list 
# it can also return the removed element 
# insert(): adds an element with specific index
# pop(): REMOVES AN ELEMENT AT SPECIFIC INDEX\

a = [5,10,15,20]
a.insert(1,100)
a.pop(3)
print(a)

