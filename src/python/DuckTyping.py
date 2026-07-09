#ducktyping
#ducktyping is , if a object has a required method , python doesn't care which class it belongs to 
# pyhton cares only about what an object can do , not what it is 
class Dog:
    def sound(self):
        print("dog barks")
class Cat:
    def sound(self):
        print("cat meows")
class Lion:
    def sound(self):
        print("Lions rores")
def animal_sound(animal): # it takes obj as argument(d, c , l)
    animal.sound()
d=Dog()
c=Cat()
l=Lion()
animal_sound(d)  # == animila_sound(d=animal) == animal.sound==d.sound()== prints ->dog barks
d.sound()

