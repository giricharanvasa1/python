a = 4
b = 0

try:
    print(a / b)

except:
    print("There is a runtime error")

print("Bye")
#try
#Python tries to execute the code inside the try block. try ante error ravachu anukunna code ni try cheyadam.
#except
#If an exception occurs, Python executes the except block.
# handleing specific exceptions 
a=4
b=0
try:
    print(a/b)
except ZeroDivisionError:
    print("zero cannot be a denominator")

print("bye")




a = 4
b = 0

try:
    print(a / b)

except ZeroDivisionError as e:
    print(e)
    print("Zero cannot be the denominator")

print("Bye")
