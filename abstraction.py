class polygon:
    def noofsides(self):
        pass
class triangle(polygon):
    def noofsides(self):
        print("i have 3 sides")
class pentagon(polygon):
    def noofsides(self):
        print("i have a 5 sides")
class hexagon(polygon):
    def noofsides(self):
        print("i have a 6 sides")
class quadrilateral(polygon):
    def noofsides(self):
        print("i have a 4 sides")
obj=quadrilateral()
print(obj.noofsides())
obj=triangle()
print(obj.noofsides())
obj=hexagon()
print(obj.noofsides())
obj=pentagon()
print(obj.noofsides())

from abc import ABC

class Animal(ABC):
    def move(self):
        pass

class Human(Animal):
    def move(self):
        print("I can walk")

class Snake(Animal):
    def move(self):
        print("I can crawl")

class Dog(Animal):
    def move(self):
        print("I can bark")

class Lion(Animal):
    def move(self):
        print("I can roar")

R=Human()
R.move()

K=Snake()
K.move()

S=Dog()
S.move()

J=Lion()
J.move()


from abc import ABC, abstractmethod
class Car(ABC):
    @abstractmethod
    def mileage(self):
        pass
class Tesla(Car):
    def mileage(self):
        print("It can give 30 km per hour")
class Suzuki(Car):   
    def mileage(self):   
        print("The mileage is 25kmph ")   
class Duster(Car):   
     def mileage(self):   
          print("The mileage is 24kmph ")   
  
class Renault(Car):   
    def mileage(self):   
            print("The mileage is 27kmph ")   
          
# Driver code   
t= Tesla ()   
t.mileage()   
  
r = Renault()   
r.mileage()   
  
s = Suzuki()   
s.mileage()   
d = Duster()   
d.mileage()




    


   

