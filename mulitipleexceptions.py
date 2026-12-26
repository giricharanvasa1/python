l = [1, 2, 3, 4]

i = int(input())

try:
    c = 5 / i
    print(l[i])

except ZeroDivisionError as e:
    print("Zero cannot be the denominator")

except IndexError as e:
    print("There is an index runtime error")

print("Bye")