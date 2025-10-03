# def add():
#     a = int(input("Enter a Number:"))
#     b = int(input("Enter a Number:"))
#     c = a+b
#     print(c)
# add()

# def vowels():
#     a = "pyspiders hebbal"
#     out = ''
#     for i in a:
#         if i in "aeiouAEIOU":
#             out+=i
#             print(out)
# vowels()


# def under_score():
#     a = 'hiee How are you'
#     out =''
#     for i in a:
#         if i == '':
#             out+='_'
#         else:
#             out+=i
#     print(out)
# under_score()


# n = 56
# for i in range(1,11):
#     print(n,'x',i,'=',n*i)






# def fibo(n):
#     a = 0
#     b = 1
#     if n == 1:
#         print(a)
#     else:
#         print(a)
#         print(b)
#         for i in range(2,n):
#             c = a+b
#             a = b
#             b = c
#             print(c)
# fibo(5)


s1 = (3,4)
s2 = (1,2)
s3 = set()
i = 0
j = 0
for i in s1:
    for j in s2:
        s3.add((i,j))
        i+=1
        j+=1
    print(s3)




