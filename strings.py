#string is a collections of characthers 
print("charan")#"" double can be used 
print('charan')#'' can be used 
print("""charan""") # """""" triple cottetions are also can be used in python
# because you wanted to write a statement like charan's book we get error
#print('charan's pen')
# so we can use dobble coteations and trople cotetions "

print("charan's book ")
print("""charan's book""")
 
b = "panda is an " \
"animal"
print(b)

# here double notions will help to execute the next line of code to 


# string indexing 
a = 'charan'
print(a)
print(a[1])  # expected is h 
# because 0 starts from c so 1 might be h 
print(a[-1])  # n
print(a[-2])  # a
print(a[-3])  # r


print(a[0])
print(a[4])
print(a[-2])
print(a[1:4]) # here 1:4 string slicing. 
#- start = 1 → included.
# end = 4 → excluded.
#- Index 1 → h
#Index 2 → a
#Index 3 → r
#Index 4 → excluded.

print(a[0:3])
print(a[2:5])
print(a[:4])
print(a[2:])

#When you don't specify the starting index, Python automatically starts from 0.
#When you don't specify the ending index, Python automatically goes until the end of the string.
print(len(a)) # we can find lenght of string useing len


# cancatination
n = 'charan'
m ='vasa'
p = n+m
print(p)

q = n+' '+m # space 
print(q)

# lower and uppper letters
c = 'cHaran'
print(c.upper())
print(c.lower())

# find 
print(p)

print(p.find('charan')) # expected 0 as in p charan starts from 0
print(p.find('vasa')) # expected 6 as vasa starts after charan letters of 6 hint: it starts from 0ton numbers

p = "charan"

print(p.find('a'))       # 2
print(p.find('r'))       # 3
print(p.find('aran'))    # 2
print(p.find('z'))       # -1

p = "programming"

print(p.find('m'))
print(p.find('gram'))
print(p.find('z'))