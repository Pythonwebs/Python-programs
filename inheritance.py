
# def add(x, y):
#     return x + y
# def subtract(x, y):
#     return x - y
# def multiply(x, y):
#     return x * y
# def divide(x, y):
#     return x / y
# print("Select operation.")
# print("1.Add")
# print("2.Subtract")
# print("3.Multiply")
# print("4.Divide")

# while True:
#     choice = input("Enter choice(1/2/3/4): ")
#     if choice in ('1', '2', '3', '4'):
#         try:
#             num1 = float(input("Enter first number: "))
#             num2 = float(input("Enter second number: "))
#         except ValueError:
#             print("Invalid input. Please enter a number.")
#             continue

#         if choice == '1':
#             print(num1, "+", num2, "=", add(num1, num2))

#         elif choice == '2':
#             print(num1, "-", num2, "=", subtract(num1, num2))

#         elif choice == '3':
#             print(num1, "*", num2, "=", multiply(num1, num2))

#         elif choice == '4':
#             print(num1, "/", num2, "=", divide(num1, num2))
#         else:
#             print("Invalid Input")

# out=[]
# for i in range(1,11):
#     out+=[i]
#     print(i)

# out=[]
# for i in range(1,51):
#     if(i%5 == 0):
#         out+=[i**3]
#         print(i)



# class demo():
#     def __init__(self,name,age,id):
#         self.name=name
#         self.age=age
#         self.id=id
# std1=demo("Bhargav","18","20ru5a0433")
# print(std1)
# print(std1.age)
# print(std1.id)
# std2=demo("ram","10","20ru5a0355")
# print(std2)
# print(std2.name)
# print(std2.__dict__)


# class person:
#     x=20
#     def greet():
#         print("hi good morning")

# obj=person()
# print(obj)
# obj.greet
# print(person.x)

    # def __init__(self):
    #     pass

# class person:
#     x=10
#     def __init__(self,sex):
#         self.sex=sex
#         self.new=self.x
#         self.x=20
#         self.myname="salman"
#         def method(self):
#             print(self.sex)

# obj=person("male")
# print(obj.x)
# print(obj.new)
# print(obj.__dict__)
# print(obj.myname)


class demo:
    x=10
    def __init__(self,xyz):
        self.xyz=xyz
    def method1(self):
        print(self.xyz)
        print(self.x)
    @ classmethod
    def method2(cls):
        print(cls.x)
        print("i am class method 2")

    @ staticmethod
    def method3(a,b):
        print(a+b)
        print("i am static method 3")

obj=demo(12)
# obj.method1()
# obj.x
obj.method2()
obj.method3(2,4)


# class laptop:
#     gadjet="laptop"
#     def method1(self):
#         return ("i am laptop")
# class mouse(laptop):
#     def method2(self):
#         return ("i am mouse")
# obj=mouse()
# print(obj.gadjet)
# print(obj.method2())
# print(obj.method1())

# class A:
#     myname="Bhargav"
#     def __init__(self,x,y):
#         self.x=x
#         self.y=y
#     def method1(self):
#         print("i am method 1")
# class B(A):
#     def __init__(self,a):
#         super().__init__(10,20)
#         self.a=a
#     def method2(self):
#         print("i am method 2")
# obj=B(10)
# print(obj.__dict__)
# print(obj.a)
# obj.method1()
# obj.method2()
# print(obj.myname)


# class bank:
#     def __init__(self,bankname,ifsc,branch):
#         self.bankname=bankname
#         self.ifsc=ifsc
#         self.branch=branch
#     def bankdetails(self):
#         print(f"{self.bank}bank")
#         print(f"ifsccode:{self.ifsc}")
#         print(f"branch:{self.branch}")
# class user(bank):
#     def __init__(self,name,mobile,gender):
#      super().__init__("icici","sbin003288","Duvvur")
#      self.name=name
#      self.mobile=mobile
#      self.gender=gender
#     def userdetails(self):
#        print(f"name:{self.name}")
#        print(f"mobile:{self.mobile}")
#        print(f"gender:{self.gender}")
# person1=user("Bhargav","7013364368","male")
# print(person1.__dict__)
# print(person1.bankdetails)
# print(person1.userdetails)
# person2=user("ram","9381713338","male")
# print(person2.__dict__)
# print(person2.bankdetails)
# print(person2.userdetails)


# class school:
#     def __init__(self,schoolname,gender,section):
#         self.schoolname=schoolname
#         self.gender=gender
#         self.section=section
#     def studentdetails(self):
#         print(f"schoolname:{self.schoolname}")
#         print(f"gender:{self.gender}")
#         print(f"section:{self.gender}")
# class student(school):
#     def __init__(self,name,grade,percentage):
#         super().__init__("english school","male","A section")
#     def method1(self):
#          print(f"name:{self.name}")
#          print(f"grade:{self.grade}")
#          print(f"percentage:{self.percentage}")
# class exams(school):
#     def __init__(self,ut1,ut2,mt1,mt2):
#         super().__init__("english school","AGrade","99%")
#         self.ut1=ut1
#         self.ut2=ut2
#         self.mt1=mt1
#         self.mt2=mt2
#     def examdetails(self):
#         print(self.ut1)
#         print(self.ut2)
#         print(self.mt1)
#         print(self.ut2)
# obj=exams("99","83","77","88")
# obj.studentdetails()
# obj.examdetails()

# class details:
#     def __init__(self,name,job,gender,mail):
#         self.name=name
#         self.job=job
#         self.gender=gender
#         self.mail=mail
# class engineer(details):
#     def __init__(self):
#      super().__init__("Bhargav","Software","male","ram@gmail.com")
#     def engineerdetails(self):
#        print(self.name)
#        print(self.job)
#        print(self.gender)
#        print(self.mail)
# class doctor(details):
#       def __init__(self):
#           super().__init__("chowdari","dentist","male","hosh@gmail.com")
#       def doctordetails(self):
#           print(self.name)
#           print(self.job)
#           print(self.gender)
#           print(self.mail)
# obj=doctor()
# print(obj.doctordetails())
# obj=engineer()
# print(obj.engineerdetails())

# class python:
#     def python_syllabus(self):
#         print("Datatypes","operators","oops")
# class javascript:
#     def javascript_syllabus(self):
#         print("numbers","functions","Dom topic")
# class html:
#     def html_syllabus(self):
#         print("Tags","tables","forms")
# class student(python,javascript,Html):
#     def __init__(self,name,id):
#         self.name=name
#         self.id=id
#     def std_details(self):
#         print(self.name,self.id)
# student1=student("salman","111")
# student1.html_syllabus()
# student1.javascript_syllabus()
# student1.python_syllabus()
# student1.std_details()

# class animal:
#     def animal(self):
#         print("i am animal")
# class cat(animal):
#     def cat(self):
#         print("i am cat meow meow")
# class dog(animal):
#     def dog(self):
#         print("i am dog bow bow")
# obj=dog()
# print("cat")
# print("dog")
# print(dog.animal)
# print(cat.animal)

# class animal:
#     def animal(self):
#         print("i am animal")
# class mammal(animal):
#     def mammal(self):
#         print("i am mammal")
# class herbivorous(animal):
#     def herbivorous(self):
#         print("i am herbivorus")
# class cow(mammal,herbivorous):
#     def cow(self):
#         print("cow is a mmmal and herbivorous")
# obj=cow()
# obj.animal()
# obj.mammal()
# obj.herbivorous()
# obj.cow()

# class addition:
#     @staticmethod
#     def add(a,b):
#         print(a+b)
# class subtraction:
#     @staticmethod
#     def sub(a,b):
#         print(a-b)
# class new(addition,subtraction):
#      @staticmethod
#      def mul(a,b):
#          print(a*b)
# class calculator(new):
#     def div(a,b):
#         print(a/b)
# calculator.add(4,66)
# calculator.sub(4,66)
# calculator.mul(4,66)
# calculator.div(4,66)

class patient:
    def __init__(self,name,age,disease):
        self.name=name
        self.age=age
        self.disease=disease
    def method1(self):
        print(self.name)
        print(self.age)
        print(self.disease)
class doctor:
    def __init__(self,prisribe):
        super(). __init__("ram","21","fever")
    def method2(self):
        print(self)


