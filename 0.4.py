import keyword
kws = keyword.kwlist
print(kws)
print(keyword.softkwlist)
my_name = "Bhargav ram"
print(len(my_name))

fruits = "apple","orange","banana"
for i in fruits:
    print(i)

print(list(range(1,9)))
print(list(range(1,30,3)))
print(list(range(11,1,-1)))
print(list(range(22,1,-1)))

sum = 0
for i in range(1,11):
    sum=sum+i
    print(sum)

prod = 1
for i in range(1,11):
    prod = prod*i
    print(prod)

n = 123
rev = 0
while(n!=0):
    rem = n%10
    rev = rev*10+rem
    n = n // 10
    print(rev)

n = int(input("Enter a Number:"))
rev = 0
temp = n
while(n!=0):
    rem = n%10
    rev = rev*10+rem
    n = n//10
if(temp == rev):
    print("Palindrome")
else:
    print("not a Palindrome")

import math
print(math.sqrt(4))

str = input('Enter a string:')
revstr = str[::-1]
print(revstr)


