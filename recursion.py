# def function():
#     statements
#     condition:
#     function name()
#     statements
# funtion name()

# factorial using recursion

# def factorial(num):
#     if num == 1:
#         return 1
#     else:
#         return(num*factorial(num-1))
# print(factorial(7))


# def recursive_fibo(n):
#     if n<=1:
#         return n
#     else:
#         return(recursive_fibo(n-1) + recursive_fibo(n-2))
# n_terms = 20
# if n_terms<=1:
#     print("Invalid input ! Please enter a positive value")
# else:
#     print("fibonacci series")
# for i in range(n_terms):
#     print(recursive_fibo(i))

# def fibonacci(n):
#     a = 0
#     b = 1
#     if n == 1:
#         print(a)
#     else:
#         print(a)
#         print(b)
#     for i in range(2,n):
#         c = a+b
#         a = b
#         b = c
#         print(c)
# fibonacci(100)

# class Addition:
#     def add(a,b):
#         print(a+b)

# class subtraction:
#     def sub(a,b):
#         print(a-b)

# class Number(Addition,subtraction):
#     def mul(a,b):
#         print(a*b)

# class Calculator(Number):
#     def div(a,b):
#         print(a/b)

# Calculator.add(2,3)
# Calculator.mul(33,88)

# my_string = input("Enter a string:")
# words = my_string.split()
# words.sort()
# for word in words:
#     print(word)

# str = "python is very easy"
# print(str[: : -1])


# str1 = "python"
# str2 = "program"
# res = str1 + str2
# print(res)


names = ['bhargav','ram','chowdari']
list = input("Enter a name:")
names.append(list)
print(names)

# list1 = [1,2,3,4,5,6,7]
# list2 = [1,2,3,4,2,3,5,7,9]

# a = set(list1)
# b = set(list2)

# if a == b:
#     print("the list1 and list2 are equal")
# else:
#     print("The list1 amd list2 are not equal")


# dict = {1:'Bhargav',2:'ram',3:'chowdari'}
# print(dict)

#def myname(first,last):
  #  return first+last
#print(f"my name is {"my name ("Bhargav;"ram)"}")

# a = 'FORfor'
# b = 'for'
# c = 'while'
# d = 'My name'
# print(a.isidentifier())
# print(b.isidentifier())
# print(c.isidentifier())
# print(d.isidentifier())


# name = 'else'
# if name.isidentifier():
#     print(f"{name} is valid identifier")
# else:
#     print(f"{name} is not a identifier")



# my_list = [1,2,3,4,5]
# subset = my_list[1:3]
# print(subset)


# def outer():
#     msg='hari'
#     def inner():
#         print(msg)
#         x=4
#         y=5
#         res=x+y
#         return res
#     return inner()
# obj=outer()
# obj()
#print(obj)
#print(obj())


