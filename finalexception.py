#try:
    # Risky code

#except:
    # Handle exception

#finally:
    # Always executes



l = [1, 2, 3, 4]

i = int(input())

try:
    print(l[i])

except IndexError:
    print("There is an index runtime error")

finally:
    print("I am inside finally")

print("Bye")