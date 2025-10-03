# print("hello world")

# 1 add two numbers
# a = 10
# b = 20
# print(a+b)

# 2 find square root
# import math
# n=int(input("enter a number:"))
# print(int(math.sqrt(n)))

# 3 Area of triangle
# a = 4
# b = 7
# c = 9
# s = (a + b + c) / 2
# area = (s*(s-a)*(s-b)*(s-c)) **0.5
# print("the area of triangle is %0.2f" %area)

# 4 Swap the variables
# x = 10
# y = 20
# temp = y
# y = x
# x = temp
# print(x)
# print(y)

# 5 number is positive or not
# n=int(input("enter a number:"))
# if(n>0):
#     print("number is Positive")
# elif(n<0):
#     print("Number is Negative")
# else:
#     print("number is Zero")

# 6 Number is odd or Even
# n=int(input("enter a number:"))
# if(n%2 == 0):
#     print("number is even")
# else:
#     print("number is odd")

# 7 Check Leap Year
# year=int(input("enter a number:"))
# if(year%200 == 0) and (year%100 == 0):
#     print("{0} is a Leap year".format(year))
# elif(year%40 == 0) and (year%100 != 0):
#     print("{0} is  a Leap year".format(year))
# else:
#     print("{0} is not a leap year".format(year))

# 8 Find the big number
# n1=int(input("enter a number:"))
# n2=int(input("enter a number:"))
# if(n1>n2):
#     print("n1 is Bigger number")
# else:
#     print("n2 is bigger number")

# 9 prime number
# count = 0
# n=int(input("enter a number:"))
# for i in range(1,n+1):
#    if(n%i == 0):
#     count=count+1
# if(count == 2):
#     print("number is prime number")
# else:
#     print("Number is not a prime number")

# 10 Factorial of a number
# n=int(input("enter a number:"))
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
#     print(fact)

# 11 multiplication table
# n=22
# for i in range(1,11):
#     print(n,'x',i,'=',n *i)

# 12 Fibonacci sequence

# n=int(input("enter a number:"))
# n1 = 0
# n2 = 1
# next_number=0
# count=1
# while(count<=n):
#     print(next_number,end="")
#     count+=1
#     n1=n2
#     n2=next_number
#     next_number=n1+n2
#     number=n1+n2

# 13 Armstrong method
# num = int(input("Enter a number: "))
# sum = 0
# temp = num
# while temp > 0:
#    digit = temp % 10
#    sum += digit ** 3
#    temp //= 10
# if num == sum:
#     print(num,"is an Armstrong number")
# else:
#     print(num,"is not an Armstrong number")

# 14 factors of a number
# n=int(input("enter a number:"))
# for i in range(1,n+1):
#     if(n%i == 0):
#         print(i)

# 15 calander
# import calendar
# yy = 2000
# mm = 1
# print(calendar.month(yy,mm))

# 16 string is palindrome or not
# my_str="aIbohPhoBiA"
# my_str=my_str.casefold()
# rev_str=reversed(my_str)
# if list(my_str) == list(rev_str):
#     print("string is palindrome")
# else:
#     print("string is not a palindrome")

# 17 number is palindrome or not
# n=int(input("enter a number:"))
# rev = 0
# temp = n
# while(n!=0):
#     rem=n%10
#     rev=rev*10+rem
#     n = n // 10
# if(temp == rev):
#     print("Number is palindrome")
# else:
#     print("Number is not a palindrome")

# 18 Rev a number
# n=int(input("enter a number:"))
# rev = 0
# while(n!=0):
#     rem = n%10
#     rev = rev*10+rem
#     n = n // 10
#     print(rev)

# 19 print ovels
# str = input("string:")
# vowels = "aeiouAEIOU"
# for i in str:
#    if(i in vowels):
#         print(i)

# 20 print constraints
# str = input("string:")
# vowels = "aeiouAEIOU"
# for i in str:
#    if(i  not in vowels):
#         print(i)

# 21 even numbers in given range
# p = int(input("enter a number:"))
# q = int(input("enter a number:"))
# for i in range(p,q+1):
#     if(i%2 == 0):
#         print(i)

#  22 sum of natural numbers
# sum = 0
# for i in range(1,5):
#     sum=sum+i
#     print(sum)

# 23 product of given range
# n1=int(input("enter a number:"))
# n2=int(input("enter a number:"))
# prod=1
# for i in range(n1,n2+1):
#     prod=prod*i
#     print(prod)

# prod  = 1
# for i in range(1,5):
#     prod = prod*i
#     print(prod)

# 24 reverse the given string
# str = input("string:")
# revstr = str[-1::-1]
# print(revstr)

# 25 sum of all elements
# li=[1,2,3]
# sum = 0
# for i in li:
#     sum=sum+i
#     print(sum)

# 26 even numbers from a list
# li=[1,2,3,4,5,6,7,8]
# for i in li:
#     if(i%2 == 0):
#         print(i)

# 27 max and min of li
# li=[1,2,3,4]
# print(min(li))
# print(max(li))

# 28 swap first and last element
# def swaplist(list):
#     get=list[-1],list[0]
#     list[0],list[-1]=get
#     return list
# newlist=[13.24,35,65,677,876]
# print(swaplist(newlist))

# 29 remove duplicate characters
# mylist =  ["a", "b", "a", "c", "c"]
# mylist = list(dict.fromkeys(mylist))
# print(mylist)

# 30 calculator
# def calc(n):
#     s=0
#     p=1
#     a=int(input("first number"))
#     b=int(input("second number"))
#     if n==1:
#         s=a+b
#         print("sum",s)
#     elif n==2:
#         p=a*b
#         print("prod",p)
#     elif n==3:
#         s=a-b
#         print("diff",s)
#     else:
#         p=a/b
#         print("divide",p)
# i=int(input("enter for calculation 1. add 2. product 3.subtract 4.divide"))
# calc(i)

# 31 
# n=input("enter the string:")
# a=len(n)
# if(a>5):
#     print("string have 5 characters")
# else:
#     print("string not have 5 characters")

# n=int(input("enter a number:"))
# if 10<=n<99:
#     print("two digit number")
# else:
#     print("not two digit number")

# n=eval(input("enter a value:"))
# if type (n) in [str,set,list,tuple,dict]:
#     print("multivalue data type")
# else:
#     print("not a multivalue datatype")

# n=121
# temp = n
# rev = 0
# while(n!=0):
#     rem = n%10
#     rev = rev*10+rem
#     n=n//10
#     if(temp == rev):
#         print("Number is palindrome")
#     else:
#         print("Number is not a palindrome")


# n=int(input("Enter a Number:"))
# sum = 0
# temp = n
# while(temp>0):
#     digit=temp%10
#     sum+=digit**3
#     temp//=10
# if(n == sum):
#     print("palindrome")
# # else:
# #     print("not a palindrome")
    


# def factorial(n):
#     if n == 1:
#         return 1
#     else:
#         return n * factorial(n-1)
# print(factorial(5))

# def fibonacci(n):
#     if n==0:
#         return 0
#     elif n==1:
#         return 1
#     else:
#         return fibonacci(n-1) + fibonacci(n-2)
# print(fibonacci(11))

from functools import reduce
def add(x,y):
    return x + y
c = [1,2,3,4,5,6]
res = reduce(add,c)
print(res)