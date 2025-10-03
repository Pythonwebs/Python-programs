def addition():
    a = int(input("Enter a Number:"))
    b = int(input("Enter a Number:"))
    c = a+b
    print(c)
addition()
    
def vowels():
    a = "Bhargav ram chowdari"
    out = ''
    for i in a:
        if i in "aeiouAEIOU":
            out+=i
            print(out)
vowels()


def under_score():
    a = "hiee how are you"
    out = ''
    for  i in a :
        if i == '':
            out+='_'
        else:
            out +=i
        print(out)
under_score()

def fibo(n):
    a = 0
    b = 1
    if n == 1:
        print(a)
    else:
        print(a)
        print(b)
        for i in range(2,n):
            c = a+b
            a = b
            b = c
            print(c)
fibo(18)