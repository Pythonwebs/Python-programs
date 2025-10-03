def even(num):
    if num%2 == 0:
        return True
    else:
        return False
print(even(4))

even = lambda num : num%2 == 0
print(even(4))

even = lambda num : num%2 == 0
print(even(4))

sqr = lambda num : num ** 2
print(sqr(4))

letter = lambda a,b : "python is Easy" if a>b else "python is not Easy"
print(letter(9,3))

def square(num):
    if num%2 == 0:
        return num**2
    else:
        return num**3
print(square(3))

square = lambda num : num **2 if num%2 == 0 else num**3
print(square(3))

sqr = lambda num : num**2
out = map(sqr,range(1,11))
print(list(out))

l = [1,2,3,4,5,6,7]
def mydef(num):
    return num%3 == 0
num = filter(mydef,1)
print(list(num))


def myfun(n):
    return len(n)
res = map(myfun,("Bhargav","ram","chowdari"))
print(list(res))
res = "Bhargav","ram","chowdari","apple","banab","aef","beee"
out = {}
for i in res:
    print({i},"=",len(i))



ages = [5, 12, 17, 18, 24, 32]
def myfun(n):
    if n >= 18:
        return True
    else:
        return False   
adults = filter(myfun,ages)
for x in adults:
    print(x)


even = [1,2,3,4,5,6,7,8]
def myfun(n):
    if n % 2 == 0:
        return even
    else:
        return False
number = filter(myfun,even)
for x in number:
    print(x)

from functools import reduce
def add(x,y):
    return x+y
c = [1,2,3,4,5,6,7,8]
total = reduce(add,c)
print(total)

a = "bhargav","ram","chowdari"
out ={}
for i in a:
    if type(i) == str:
        out[i]=len(i)
        print(out)

def mydef(n):
    return len(n)
res = map(mydef,("Bhargav","ram","chowdari"))
print(list(res))