
#encapsulation 

# class Student:
#     def __init__(self, name,age,gender):
#         self.name = name   # state
#         self._age = age #protected 
#         self.__gender=gender # private
#     def print_name(self):
#         print(f"My name is {self.name}")
#     def how_old_are_you(self):
#         print(f"I am {self._age} years old ")
#     def getter(self):
#         return self.__gender
#     def setter(self,gender):
#         self.__gender=gender
# obj1= Student('Abhilash A',21,'male')
# obj1.print_name()
# print(obj1.name)
# obj1.how_old_are_you()
# print(obj1.getter())


#outside __int__
class Age:
    def age(self,ageof):
        print(f"i am kK {ageof} years old")
person1=Age()
person1.age(21)