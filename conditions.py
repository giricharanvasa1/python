a=int(input("entre a number:"))
if a == 4:
    print ('a is 4') # in python we dont use {} for if else statements we use indentation for if else statements and it is a predefined fuction in python  
    print ('inside') # and also the print statement should hava some space like this
elif a == 2:
    print('it is a elif statement ')
     # here elif is used to check the if condtion is flase then it checks the elif condition 
     #elif is used between if and else statement and it is used to check the condition if the if condition is flase then it checks the elif condition
     # elif is flase then it checks else condition 
else:
   print('outside')


# greater than and lesser than operations use condtional statements
b=int(input('enter b value:'))
if b >3:
    print(' b is greater than 3')
if b <3:
    print('b is lesser than 3')
if b==3:
    print('b is not lesser or greater that 3 it is equal to 3')

#nested if statements
c = int(input("enter c value:"))
if c > 5:
        print('c is greater than 5')
if c < 10:
        print('c is lesser than 10')
        if c >5 and c<10:
            print( 'c is between 5 and 10' )