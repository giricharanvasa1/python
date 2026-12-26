l = [1, 2, 3, 4]

print("Provide the index of element to be printed")

i = int(input())

print(l[i])

#another method 
l = [1, 2, 3, 4]

print("Provide the index of element to be printed")

i = int(input())

try:
    print(l[i])

except IndexError as e:
    print("There is an index runtime error")

print("Bye")