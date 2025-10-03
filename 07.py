x = int(input("Enter a Number:"))
y = int(input("Enter a Number:"))
# print(x+y)
x = x+y
y = x-y
x = x-y
print(x,y)

x = 3
y = 5
temp = y
y = x
x = temp
print(x,y)

n = 1234
x = str(n)[::-1]
print(x)


n = 200
for i in range(1,11):
    print(n,'*',i,"=",n*i)

li = [4,5,6,2,3,9,1,4,5,6,3]
n=int(input("enter the number: "))
for i in li:
 if i==n:
    print("Number exist")
    break
else:
    print("number dont exist")


n = 5
for i in range(0,n):
    for j in range(0,n-i):
        print(end = " ")
    for k in range(0,i+1):
        print("*",end = " ")
    print()

n = 5
for i in range(0,n):
    for j in range(0,n-i):
        print(end = " ")

    for k in range(0,i+1):
        print("*",end = " ")
    print()


for i in range(1,50):
    if i%2 == 1:
        print(i,end = ' ')


import random
import string
def random_string(stringlength):
    letters = string.ascii_letters
    return "".join(random.choice(letters) for i in range(stringlength))
print("random string is",random_string(5))


import secrets
OTPgenerator = secrets.SystemRandom()
otp = OTPgenerator.randrange(100000,999999)
print(otp)

tuple = (1,2,3,4,5,6)
r = tuple[::-1]
print(r)

keys = ['ten','one','two']
values = [10,1,2]
my_dict = zip(keys,values)
result = dict(my_dict)
print(result)


dict1 = {'Ten': 10, 'Twenty': 20, 'Thirty': 30}

dict2 = {'Thirty': 30, 'Fourty': 40, 'Fifty': 50}

dict = {**dict1,**dict2}
print(dict)

li = [6,3,7,9,7,8,]
li.sort()
print(li[5])


