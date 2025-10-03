my_list = [1,2,3,4]
print(my_list)
my_list[1] = 7
print(my_list)


my_tuple = (1,2,3,4)
# my_tuple[0] = 9
print(my_tuple[2])

import keyword
kws = keyword.kwlist
print(kws)

employee_dict = {
    101 : "Bhargav",
    102 : "Bhargav",
    103 : "Bhargav",
    104 : "Bhargav",
    105 : "Bhargav",
}
print('Employee Dictionary:')
print(employee_dict,end = " ")


my_list = [1,2,3,4,5,6,7,8,9]
print(my_list[6] + my_list[8])

print(list(range(11,1,-2)))

prod = 1
for i in range(1,7):
    prod = prod * i
    print(prod,end = " ")

n = int(input('Enter a Number'))
if n%2 == 0:
    print(f"{n} is a Even Number")
else:
    print(f"{n}  is not a Prime Number")

a = 20
b = 30
a,b = b,a
print(a)
print(b)


n = int(input("Enter a Number:"))
for i in range(1,n+1):
    if n%i == 0:
        print(i)

n = int(input("Enter a Number:"))
count = 0
for i in range(1,n+1):
    if n%i == 0:
        count = count + 1
if count == 2:
    print('Prime Number')
else:
    print('not a prime Number')

year = int(input('Enter a year:'))
if year%200 == 0 and year%100 == 0:
    print("{0} is a Leap year".format(year))
elif year%40 == 0 and year%100 != 0:
     print("{0} is a Leap year".format(year))
else:
      print("{0} not a Leap year".format(year))

n = 123
rev = 0
while n != 0:
    rem = n%10
    rev = rev * 10 + rem
    n = n // 10
    print(rev)

n = int(input('Enter a Number:'))
temp = n
rev = 0
while n!=0:
    rem = n%10
    rev = rev * 10 + rem
    n = n // 10
if temp == rev:
    print('palindrome')
else:
    print('Not a Palindrome') 

str = input('Enter a String:')
revstr = str[::-1]
if str == revstr:
    print("palindrome")
else:
    print('Not a palindrome')

str = input('Enter a String:')
vowels = "AEIOUaeiou"
for i in str:
    if i not in vowels:
        print(i)


a = ("bhargav","ram","chowdari")
out = {}
for i in a:
    if type(i) == str:
        out[i] = len(a)
        print(out)

n = int(input("Enter a Number:"))
count = 1
n1 = 0
n2 = 1
next_num = n1
while count <= n:
    print(next_num,end = " ")
    count += 1
    n1 = n2
    n2 = next_num
    next_num = n1 + n2

n = int(input("Enter a Number:"))
temp = n
sum = 0
while temp>0:
    digit = temp%10
    sum += digit ** 3
    temp //= 10
if sum == n:
    print("Armstrong Number")
else:
    print("Not a Armstrong")


def swap_list(list):
    get = list[0],list[-1]
    list[-1],list[0] = get
    return list
new_list = [1,2,3,4,5,6]
print(swap_list(new_list))

arr = [4,8,2,7,1,9]
res = sorted(arr,reverse=True)
res1 = sorted(arr)
print(res,res1)


nums = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
primes = []
for n in nums:
    if n > 1:
        for i in range(2,n):
            if n%i == 0:
                break
        else:
            primes.append(n)
print("Prime Numbers:",primes)

li = [1,2,3,4,5,1,2,3,6,7]
my_list = list(set(li))
print(my_list)


a = "apple","banana"
res = " ".join(a)
print(res)

text = "apple apple apple"
new_text = text.replace("apple", "banana", 2)
print(new_text)

li = [10,29,39]
a,b,c = li
print(a)


class A:
    def addition(self,a,b):
        print(a+b)
class B(A):
    def addition(self, a, b):
        print(a+b)

obj = B()
obj.addition(1,2) 
obj.addition(1,2)       
    

