# class addition:
#     @staticmethod
#     def add(a,b):
#         print(a+b)
# class subtraction:
#     @staticmethod
#     def sub(a,b):
#         print(a-b)
# class new(addition,subtraction):
#     def mul(a,b):
#         print(a*b)
# class calculator(new):
#     def div(a,b):
#         print(a/b)
# calculator.add(2,4)
# calculator.mul(2,4)
# calculator.sub(2,4)
# calculator.div(2,4)

# class A:
#     a=20
#     b=30
#     def __init__(self,a,b):
#         self.a=a
#         self.b=b
# class B:
#     pass
# class C:
#     a=2000
#     p=10
#     q=50
# class D:
#     z="hiee"
# print(A.a,A.b)
# print(C.p,C.a,C.q)
# print(D.z)

# class upper:
#     u='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
# class lower:
#     l='abcdefghijklmnopqrstuvwxyz'
# class number:
#     n='1234567890'
# class char(upper,lower,number):
#     '@!#$%^&*()_+'
# print(upper.u)
# print(char.u,char.l,char.n)


# class demo:
#     def __init__(self,name,age,id):
#         self.name=name
#         self.age=id
#         self.id=id
# std1=demo('ram',22,"20ru5a0433")
# print(std1.name)
# print(std1.__dict__)
# print(std1)
# std2=demo("ajith",22,"202dsf")
# print(std2.age)
# print(std2.__dict__)

# class Animal:
#     x=10
#     def __init__(self,animal,sound):
#         self.animal=animal
#         self.sound=sound
#     def animal_sound(self):
#         print(self.animal)
#         print(self.sound)
# obj1=Animal("dog","bow bow")
# print(obj1.animal)
# print(obj1.sound)
# print(obj1.x)


# class person:
#     x=10
#     def greet(self):
#         print("Hi good morning")
# obj=person()
# print(obj.x)
# obj.greet()

# class person:
#     x=10
#     def __init__(self):
#         self.new=self.x
#         self.x=20
#         self.myname="ram"
# obj=person()
# print(obj.x)
# print(obj.new)
# print(obj.__dict__)
# print(obj.myname)

# class demo:
#     x=10
#     def __init__(self,xyz):
#         self.xyz=xyz
#     # @instance/object method
#     def method(self):
#         print(self.xyz)
#         print("Hi good")
#     # @cls method
#     def method1(cls):
#         print(cls.x)
#         print("I am class method")
#     @staticmethod
#     def method2(a,b):
#         print(a+b)
#         print("I am static method")
# obj=demo(2)
# obj.method()
# obj.method1()
# obj.method2(2,4)

# class A:
#     name = "super"
#     def method1(self,x):
#         print(x)
#         print("super class")
# class B(A):
#     y='spider'
#     def method2(self):
#         print("subclass")
# obj=B()
# print(obj.name)
# obj.method1(2)
# print(obj.y)
# obj.method2()

# class laptop:
#     gadjet="Laptop"
#     def method1(self):
#         print("I am laptop")
# class mouse(laptop):
#     gadjet="Mouse"
#     def method2(self):
#         print("I am mouse")
# obj=mouse()
# print(obj.method1())
# print(obj.method2())
# print(obj.gadjet)
# obj.method1


# class A:
#     myname = "Bhargav"
#     def __init__(self,a,b):
#         self.a=a
#         self.b=b
#     def method1(self):
#         print("I am method 1")
# class B(A):
#     def __init__(self,c):
#         super(). __init__(30,40)
#         self.c=c
#     def method2(self):
#         print("I am method 2")
# obj=B(10)
# print(obj.a)
# print(obj.b)
# print(obj.__dict__)
# print(obj.myname)
# obj.method1()
# obj.method2()

# class Bank:
#     Name="Bhargav"
#     def __init__(self,name,branch,id):
#         self.name=name
#         self.branch=branch
#         self.id=id
#     def method1(self):
#         print("I am bank member")
# class user(Bank):
#     def __init__(self,mobile,accno,gender):
#         super(). __init__("Chowdari","Duvvur",247)
#         self.mobile=mobile
#         self.accno=accno
#         self.gender=gender
#     def method2(self):
#         print("I am method 2")
# obj=user(7013364368,"SBIN0003233","Male")
# print(obj.Name)
# print(obj.method1())
# print(obj.method2())
# print(obj.name)
# print(obj.__dict__)

# class School:
#     Name="Ram"
#     def __init__(self,schoolname,section,place):
#         self.schoolname=schoolname
#         self.section=section
#         self.place=place
#     def school_details(self):
#         print("I am in Government School")
# class student(School):
#     def __init__(self,name,age,grade):
#         super(). __init__("Sri veda vyasa high school","A section","Mydukur")
#         self.name=name
#         self.age=age
#         self.grade=grade
#     def student_details(self):
#         print("I am 7th class student")
# obj=student("Bhargav",15,"A+")
# obj.school_details()
# obj.student_details()
# print(obj.__dict__)
# print(obj.Name)

# class A:
#     a=20
#     b=10
#     def __init__(self):
#         print("I am method one")
# class B(A):
#     r=10
#     s=20
# class C(B):
#     p=40
#     q=60
# obj=C()
# print(A.a,A.b)
# print(B.r,B.s)
# print(C.q,C.p)

# class Bank:
#     def __init__(self,name,ifcs,branch):
#         self.name=name
#         self.ifsc=ifcs
#         self.branch=branch
#     def method(self):
#         print(self.name)
#         print(self.ifsc)
#         print(self.branch)
# class Manager(Bank):
#     def __init__(self,mname,loan,cheque):
#         super(). __init__("SBI","SBIN0003244","Duvvur")
#         self.mname=mname
#         self.loan=loan
#         self.cheque=cheque
#     def method1(self):
#         print(self.mname)
#         print(self.loan)
#         print(self.cheque)
# class Customer(Manager):
#     def __init__(self,accno,age,balance):
#         super(). __init__("Ram",30000,"thousand")
#         self.accno=accno
#         self.age=age
#         self.balance=balance
#     def method2(self):
#             print(self.accno)
#             print(self.age)
#             print(self.balance)
# obj=Customer("32080430242","21","fourty")
# obj.method()
# obj.method1()
# obj.method2()
# print(obj.__dict__)
# print(obj.method())

# class School:
#     def __init__(self,schoolname,district,state):
#         self.schoolname=schoolname
#         self.district=district
#         self.state=state
#     def method(self):
#         print(self.schoolname)
#         print(self.district)
#         print(self.state)
# class Student(School):
#     def __init__(self,name,section,age):
#         super().__init__("Government school","Kadapa","Andhra")
#         self.name=name
#         self.section=section
#         self.age=age
#     def method1(self):
#         print(self.name)
#         print(self.section)
#         print(self.age)
# class Exams(Student):
#     def __init__(self,maths,english,social):
#         super().__init__("Bhargav","A-section","21")
#         self.maths=maths
#         self.english=english
#         self.social=social
#     def method2(self):
#         print(self.maths)
#         print(self.english)
#         print( self.social)
# obj=Exams("99","82","77")
# print(obj.method())
# print(obj.method1())
# print(obj.method2())
# print(obj.__dict__)

# class parent:
#     def __init__(self,a,b):
#         self.a=a
#         self.b=b
#     def method1(self):
#         print("I am method 1")
# class child1(parent):
#     def __init__(self,c):
#         super().__init__(10,20)
#         self.c=c
#     def method2(self):
#         print("I am method 2")
# class child2(parent):
#     def __init__(self,d):
#         super().__init__(20,40)
#         self.d=d
#     def method3(self):
#         print("I am method 3")
# obj=child2(40)
# print(obj.__dict__)

# class Details:
#     def __init__(self,name,gender,job,id):
#         self.name=name
#         self.gender=gender
#         self.job=job
#         self.id=id
# class Engineer(Details):
#     def __init__(self):
#         super().__init__("Bhargav","Male","Engineer","2044")
#     def details(self):
#         print(self.name)
#         print(self.gender)
#         print(self.job)
#         print(self.id)
# class Doctor(Details):
#     def __init__(self):
#         super().__init__("Ram","Male","Doctor","3022")
#     def details(self):
#         print(self.id)
#         print(self.name)
# obj=Doctor()
# obj.details()
# print(obj.__dict__)

class Python:
    def python_syllabus(self):
        print("datatypes","operators","OOPS",)
class Javascript:
    def javascript_syllabus(self):
        print("BOM","DOM","Arraya","Modules")
class HTML:
    def Html_syllabus(self):
        print("forms","tables","lists")
class Student(Python,Javascript,HTML):
    def __init__(self,name,id):
        self.name=name
        self.id=id
    def std_details(self):
        print(self.name,self.id)
Student=Student("Bhargav","233")
Student.Html_syllabus()
Student.python_syllabus()
Student.javascript_syllabus()
Student.std_details()








