def sayhello(): # without parmetres
    print('hello')
    print('hi')

sayhello()

def add(a,b):# here a,b are paremeters or arguments 
    print(a+b)
add(3,5) # here 3 goes to a ,and 5 goes to b 
#add() # error expected 


def sub(u,v):
    return u-v
z= sub(9,4)
print(z)
 # so what is the use of functions ? 
 # we can create a function once and use it as many times as we want 


def func(a):
    a = a+10
    return a
#code
a=5
func(a)
print(a) # here a is not returning 
# ifwe write a=func(a) output would be 15


def square(a):
    ans = a*a
    return ans
a=4
a=square(a)# here answer returns 
print(a)


def func():
    print('hello')
    return
    return('world')
func()

# doc srting
def sayhi(name):
    """this function is used to say hi """
    print('hi',name)

sayhi('charanvasa')

# so what is this ?
# this is used to know why we have writen this code 
# as we mention """" this function is used to say hi """"
# it will be mentioned it that 
# so how do we call that <_>?
print(sayhi.__doc__) # excepeted output this function is used to say hi
