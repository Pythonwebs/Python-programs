def is_palindrome(string):
    reversed_string = string[::-1]
    return string == reversed_string

word = "madam"
if is_palindrome(word):
    print(f"{word} is a Palindrome")
else:
    print(f"{word} is not a palindrome")


n = int(input("Enter a Number:"))
fact = 1
for i in range(1,n+1):
    fact = fact*i
    print(fact)

n = int(input("Enter a Number:"))
count = 0
for i in range(1,n+1):
    if(n%i == 0):
        count = count+1
    if count == 2:
        print("Number is a Prime")
    else:
        print("Number is not a Prime ")


n = 231
rev = 0
while n!=0:
    rem = n%10
    rev = rev*10+rem
    n = n//10
    print(rev)

n = int(input("Enter a Number:"))
rev = 0
temp = n
while n!=0:
    rem = n%10
    rev = rev * 10 + rem
    n = n//10
    if( temp == rev):
        print("Palindrome")

    else:
        print("not a Palindrome")


n = int(input("Enter a Number:"))
sum = 0
temp = n
while temp > 0:
    digit = temp % 10
    sum += digit **3
    temp //= 10
    if(n == sum):
        print(n,"is a Armstrong Number")
    else:
        print(n,"Not a Armstrong Number")


n = int(input("Enter a Number:"))
n1 = 0
n2 = 1
next_num = n2
count = 1
while count <= n:
    print(next_num,end = " ")
    count +=1
    n1 = n2
    n2 = next_num
    next_num = n1 + n2


rows = 5
for i in range(rows):
    for j in range(i+1):
          print("* ",end="")
    print()


rows = 5
for i in range(rows):
    for j in range(i+1):
        print(j+1,end="")
    print()

import keyword
kws = keyword.kwlist
print(kws)
print(len(kws))
print(keyword.softkwlist)

name = "Bhargav ram chowdari"
fname = name[:11]
lname = name[11:]
print(fname)
print(lname)

print(name[::-1])
print(name[::-2])

for i in "Bhargav":
    print(len(i),i.split())
    print(i)
    print(len(i),i)

phone_number = "701-336-4368"
for i in phone_number:
   if i == "-":
      continue
   print(i, end="")

for i in range(1,10):
    print(i,end = "")

for i in range(1,33):
    if i == 20:
        pass
    else:
        print(i,end = " ")

food = ["Tea","coffe","Water","Juice","Bear"]
print(food[0])

print(food[1],[3],food[3],[6],food[2],[9])
food[1] = "tea"
print(food[0],[1])
print(food[2]:"4",food[3]:"6",food[1]:"9")

food.append("ice cream")
food.remove("Tea")
food.pop()
food.sort()
food.clear()


for x in food:
    print(x, end=" ")

drinks = ["coffe","tea","Juice"]
dinner = ["Chicken","Mutton","fish"]
snacks = ["Gobi","vada","Poori"]

food = [drinks,dinner,snacks]
print(food)

print(food[0][2])


Capitals = {"India":"Delhi",
            "Japan":"Tokyo",
            "USA":"Wasshington DC",
            "China":"Beijing"}

print(Capitals["India"])

name = "Bhargav ram"
First_name = name[:7].upper()
Last_name = name[8:].lower()

print(First_name)
print(Last_name)
print(name[-1])

def hello():
    print("Hello World....!")
hello()

def add(n1,n2):
    sum = n1 + n2
    return sum
print(add(2,5))

def add(*args):
    sum = 0
    for i in args:
        sum +=i
    return sum
print(add(1,2,3,4,5,6))

import random
x = random.randint(1,100000000)
y = random.random()
print(y)


cards = [1,2,3,4,5,6,7,8,9,"A","J","Q","K"]

random.shuffle(cards)
print(cards)

try:
    numerator = int(input("Enter a Number:"))
    denominator = int(input('Enter a Number:'))
    result = numerator / denominator
    print(result)
except ZeroDivisionError:
    print("You can't divide by zero")
except Exception:
    print("Enter Numerical Values")

finally:
    print("Please Enter number after a Zero")

import random as r
num = r.random()
print(num)

import time as t
print(t.ctime())

hours = t.localtime().tm_hour
min = t.localtime().tm_min
sec = t.localtime().tm_sec

print(hours,":",min,":",sec)

a = ["abc","3+4j","[10,20,30]","python"]
out = {}
for i in a:
    if type(i) == str:
        out[i]=len(i)
        print(out)

a = ["apple","banana","Mango","cherry","orange"]
out = {}
for i in a:
    if type(i) == str:
        out[i] = len(i)
        print(out)

for i in range(1,100,2):
    print(i,end=" ")


a = "Bhargav ram Chowdari"
out = {}
for i in a:
    if type(i) == str:
        out[i] = len(i)
print(out)


a = ["bhargav","ram","chowdari"]
out = {}
for i in a:
    if type(i) == str:
        out[i] = len(i)%2 == 0
        print(out)

