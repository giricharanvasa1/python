#comment is used which comment is used to explain the code and hash symbol is used as comment which does not execute in python
#in this // are gona work in python so we use #coment 
#additionof two numbers
print(2+1)

# name
#print(charan)# with out ""

# name 
print ("charan") #with "" # in python " are used for printing a name instead it uses''
# name 
print('charan') 
# what is we dont use '' for printing a name then it gives error
#print(charan) #it gives error because charan is not defined in python as python does know it is a name that we used to print 

#lets print giri charan diffent ways
print ('giri charan')
print('giri')
print('charan')
print('1 giri' + 'charan')
print ('2 giri',end='')
print('charan')
print('3 giri''\n charan') #\n is used to print in next line
print('4 giri'+'\ncharan')


#predefined varables
a=12
b=14
print(a)
print(b-a)# here a is also a char like charan know then why we not used 'for printing a and b because a and b are predefined varables in the python and charaters 

print('a')# here a is printed because we used '' for printing a and b because a and b are predefined varables in python and charaters are not predefined varables in python so we used ''fro printing characters and we did not used ''fuction for printing predifined varables 
 # speration 
print(a,b)

print(a,b,sep='-')# here sep is used to seprate the values of a and b with -symbol and it is a predefinrd function in python 

#input
a=input()
print(a) # input is used to take input from the user and it is a predefined function in python


num1=input('please enter number 1:')
num2=input('please enter number 2:')
print(num1+num2) # here the out put is num1num2 not num1+num2 because num1 and num2 are loaded as strings 
#so we have to convert them into int or float to get correct answer 
res = num1 + num2
print(res)


num1 =int(num1)# here we converted num1 into int and stored it in num1 
num2 =int(num2)# here we converted num2 into int and stored it in num2 
print(num1+num2)