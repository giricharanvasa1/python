for i in range(1,6):
    if i == 3:
        continue
    print(i)
#The continue statement is used inside loops (for and while).
#It skips the current iteration and moves to the next iteration.

print ( 'odd numbers:')


for i in range(1, 11):
    if i % 2 == 0:
        continue

    print(i)


print('while continue statement:')

i = 1
while i <= 5:
    if i == 3:
        i += 1
        continue

    print(i)
    i += 1

