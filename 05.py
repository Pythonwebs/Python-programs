a = [1,2,"Bhargav","pavan",3,4,"Manohar"]
res = a.append("Mahesh")
res = a.append()
res = a.insert(8,"ram")
res = a.pop(5)
res = a.reverse()
res = a.reverse()
a = [1,2,9,3,8,3,8]
res = a.sort()
print(a)
res1 = a.sort(reverse = bool)
print(res1)

a = [1,2,"Bhargav",4,5,"ram","Chowdari",6,7,"Manohar",9,10,2,"Pavan"]
res = a.index("Pavan")
res = a.count(2)
print(res)

rows = int(input("Enter a Number:"))
for i in range(rows):
    for j in range(i+1):
        print("*",end = "")
    print(" ")

rows = int(input("Enter a Number:"))
for i in range(rows):
    for j in range(i+1):
        print(j+1,end = "")
    print()

rows = int(input("Enter a Number:"))
for i in range(rows,0,-1):
    for j in range(0,i):
        print("*",end = "")
    print("")

rows = int(input('Enter a Number:'))
for i in range(rows):
    for j in range(i+1):
        print("*",end = " ")
    print()


class Calculator:
    def add(self,x,y):
        return x+y
    def sub(self,x,y):
        return x-y
    def mul(self,x,y):
        return x*y
    def divide(self,x,y):
        if y != 0:
            return x/y
        else:
            return("Cannot divided by 0")
calculator = Calculator()

result = calculator.add(2,5)
print("2 + 3 =",result)

result = calculator.sub(10,5)
print("10 - 5 =",result)

result = calculator.mul(2,5)
print("2 * 5 =",result)

result = calculator.divide(32,0)

import keyword
kws = keyword.softkwlist
print(kws)

t = {1,2,9,1,2,34,(10,20,30)}
print(t)

# l = [1,2,3,6,[5,6,7]]
# print(l)


str = ("bhargav")
print(str[-4:1:-1])


input_string = "programming"
char_count = {}
for char in input_string:
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1
for char, count in char_count.items():
    if count > 1:
        print(f"'{char}' appears {count} times")



string = "programming"
count = {}
for i in string:
    if i in count:
        count[i] += 1
    else:
        count[i] = 1
for i,j in count.items():
    if j > 1:
        print(f"'{i}'appears {j} times")
li = [1,2,34]
print(li[4])

def fibonacci_num(n):
    if n <= 1:
        return n
    else:
        return(fibonacci_num(n-1) + fibonacci_num(n-2))
num = 10
if num <= 1:
    print("Invaid input")
else:
    print("Fibonacci number:")
for i in range(num):
    print(fibonacci_num(i))


def Recur_facto(n): 
    if (n == 0): 
        return 1
    return n * Recur_facto(n-1) 
print(Recur_facto(6))


n = 6
fact = 1
for i in range(1,n+1):
    fact = fact*i
print(fact)