# object oriented 

# object
# real life entity

#  2 
# attributes - define an object 
# behaviors - defines the use of AN object

# class - blueprint
# to create an object 
# object is an instance of a class 

# METHORDS - these are functions without a class
# class Car:
#     def __init__(self,n,c):
#         self.name = n
#         self.colour = c 
#         # print("object is created")
#     def start(self):
#         print(f"{self.name} has started")
#     def travel(self):
#         print( f" {self.name} is travelling ")
#     def stop (self):
#         print(f"{self.name} stopped")

# c1 = Car
# c2 = Car("audi","black")  
# c3 = Car
# c2.start()
# c2.travel()
# c2.stop()

# class Bike :
#     def ignition():
#         print("used to start Bike ")
#     def clutuh():
#         print("used to change gear ") 

# B1 = Bike 
# b2 = Bike
# B1.ignition()
# b2.clutuh()

# constructor is a methord of class 
# _init_()

class Student:
    def __init__(self,name,Mk1,Mk2,Mk3,Mk4,Mk5):
        self.name= name
        self.Mk1= Mk1
        self.Mk2= Mk2
        self.Mk3= Mk3
        self.Mk4= Mk4
        self.Mk5 = Mk5
    def sumofmarks(self):
        return self.Mk1+self.Mk2+self.Mk3+self.Mk4+self.Mk5
    def average(self):
        return self.sumofmarks()/5
    def display(self):
        print(f"student{self.name}has a mark of {self.Mk1},{self.Mk2},{self.Mk3},{self.Mk4},{self.Mk5} and has a sum of {self.sumofmarks()} and an average mark of {self.average()}")
s1 = Student("jairus",35,40,35,45,46)
s1.display()

# odd or even
# quiz with a timer  