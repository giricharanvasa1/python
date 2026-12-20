#  recurrions is a function calling it self 
def fact(n):
    if n==1 or n==0:
        return 1
    else:
        return n*fact(n-1) # n = 3 → 3 * fact(2)calls function with 2
x=fact(3)
print(x)

def pow(x,n):
    if n==1:
        return x
    else:
        return x*pow(x,n-1)