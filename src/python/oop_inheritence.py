# #defination 
# class Employee:
#     def __init__(self):
#         print("Employee Constructor")


# class Manager(Employee):
#     def __init__(self):
#         super().__init__()
#         print("Manager Constructor")

# M1=Manager()


# #Duck Typing
# class Dog:
#     def sound(self):
#         print("Bark")
# class Cat:
#     def sound(selff):
#         print("meow")
# def animal_sound(animal):
#     animal.sound()
# animal1=Dog()
# animal2=Cat()
# animal_sound(animal1)
# animal_sound(animal2)



# #Method overiding :
# #Runtime polymorphism is achived in pyhotn usign the Method Overiding ,
# #where the child class provides its own version of the method already defined in parent class
# #exampel 
# '''Vehicle.start()

# Car     -> Starts Car Engine
# Bike    -> Starts Bike Engine
# Bus     -> Starts Bus Engine  '''

# class Vehical:
#     def start(self):
#         print("Start the vehical")
# class Car(Vehical):
#     def start(self):
#         print("Start the Car")
#         super().start()
# class Bike:
#     def start(self):
#         print("starts the Bike")
# Vehical1=Vehical()
# Vehical2=Car()
# Vehical3=Bike()
# Vehical2.start()


#operator overloading 

class addition:
    def __init__(self,number,chare):
        self.number=number
        self.chare=chare
    def add(self):
        return self.number + ord(self.chare)
obj1=addition(12,'A')
print(obj1.add())