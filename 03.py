def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a * b
def div(a,b):
    return a/b

print("Please select the operation")
print("a.add")
print("b.sub")
print("c.mul")
print("d.div")
choice = input('please Enter choice(a/b/c/d):')
n1 = int(input('Enter first Number:'))
n2 = int(input("Enter second Number:"))
if (choice == "a"):
    print(n1,"+",n2,"=",add(n1,n2))
elif choice == "b":
    print(n1,"-",n2,"=",sub(n1,n2))
elif choice == "c":
   print(n1,"*",n2,"=",mul(n1,n2))
elif choice == "d":
    print(n1,"/",n2,"=",div(n1,n2))
else:
    print("Invalid input")

class Demo:
    def __init__(self,name,age,id):
        self.name = name
        self.age = age
        self.id = id
std1 = Demo("Bhargav",21,"20ru5a0433")
print(std1.name)
print(std1.age)
print(std1.id)
print(std1.__dict__)


class Animal:
    x = 10
    def __init__(self,animal,sound):
        self.animal = animal
        self.sound = sound
    def animal_sound(self):
        print(f"{self.animal}sounds{self.sound}")
obj1 = Animal("dog"," bow bow")
print(obj1.x)
print(obj1.animal)
print(obj1.animal_sound())

obj2 = Animal("cat","meow meow")
print(obj2.x)
print(obj2.animal)
print(obj2.animal_sound())

class person():
    x = 10
    def greet(self):
        print("Hi good Morning")
obj = person()
print(obj)
print(obj.x)
obj.greet()
print(person.x)


class person:
    x = 10
    def __init__(self):
        self.new = self.x
        self.x = 20
        self.my_name = "bhargav"
obj = person()
print(obj.x)
print(obj.new)
print(obj.__dict__)


class Demo:
    x = 10
    def __init__(self,xyz):
        self.xyz = xyz
    def method1(self):
        print("Im object method")
        print(self.xyz)
        print(self.x)
    def method2(cls):
        print(cls.x)
        print("im class method")
    def method3(a,b):
        print(a+b)
        print("im static method")
obj = Demo(2)
obj.method1()
obj.method2()
obj.method3(1,2)


class A:
    name = "super"
    def __init__(self,x):
        print(x)
        print("super class")
class B(A):
    y = "jsp"
    def method(self):
        print("sub class")
obj = B(3)
print(obj.name)
print(obj.y)
print(obj.method())

class laptop:
    gadget = "Laptop"
    def method1(self):
        print("im a Laptop")
class Mouse(laptop):
    def method2(self):
        return f"i'm mouse,i can operate",(self.gadget)
obj = Mouse()
print(obj.gadget)
print(obj.method1())
print(obj.method2())

class A:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def method1(self):
        print("I'm method 1")
class B(A):
    def __init__(self,a,b):
        super().__init__(2,4)
        self.a = a
        self.b = b
    def method2(self):
        print("I'm method 2")
obj = B(9,7)
print(obj.method1())
print(obj.method2())
print(obj.__dict__)

class Bank:
    def __init__(self,Name,branch,location):
        self.Name = Name
        self.branch = branch
        self.location = location
    def method1(self):
        print("i;m method 1")
class User(Bank):
    def __init__(self,number,amount,age):
        super().__init__("SBI","Duvvur","Kadapa")
        self.number = number
        self.amount = amount
        self.age = age
    def method2(self):
        print("i;m method 2")
obj = User(331234552,25000,22)
print(obj.method1())
print(obj.method2())
print(obj.Name)
print(obj.__dict__)
    

class parent:
    pass
class child1(parent):
    pass
class child(parent):
    pass

class parent:
    def __init__(self,a,b):
        self.a = a
        self.b = b
    def method1(self):
        print("i'm method 1")
class child1(parent):
    def __init__(self,c):
        super().__init__(1,2)
        self.c = c
    def method2(self):
        print("i'm method 2")
class child2(parent):
    def __init__(self,d):
        super().__init__(3,4)
        self.d = d
    def method3(self):
        print("i'm method 3")
obj = child2(4)
print(obj.__dict__)
print(obj.method1())
print(obj.method3())

obj1 = child1(6)
print(obj1.__dict__)
print(obj1.method1())
print(obj1.method2())

class python:
    def python_syllabus(self):
        print("operattors","Data types","Control statements")
class SQL:
    def sql_syllabus(self):
        print("DBMS","Normalization","Tables")
class Javascript:
    def javascript_syllabus(self):
        print("Dom","Bom","arrays")
class Student(python,SQL,Javascript):
    def __init__(self,name,age,Gender):
        self.name = name
        self.age = age
        self.Gender = Gender
    def method1(self):
        print(self.name,self.age,self.Gender)
obj = Student("Bhargav",21,'Male')
print(obj.__dict__)
print(obj.python_syllabus())
print(obj.javascript_syllabus())
print(obj.sql_syllabus())


    
    
    



