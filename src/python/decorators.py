#"A decorator is a function that extends the behavior of another function 
# without modifying the original function, 
# and the original function is passed as an argument to the decorator."

# def add_topings(func):
#     def wrapper(a):
#         print("Add toppings also")
#         func(a)
#     return wrapper



# @add_topings
# def icecream(typeof):
#     print(f"i wnat a {typeof} icecream")
# typeof=input("What type of icecream do u need:")
# icecream(typeof)

# def upper(func):
#     def wrapper(name):
#         new_name=name.upper()
#         func(new_name)
#     return wrapper

# @upper
# def ask_name(name):
#     print(f"my name is {name}")
# name=input("Enter your name :")
# ask_name(name)


#adding two numbers 

# def addition(func):
#     def wrapper(a,b):
#         sum= a+b
#         func(sum)
#     return wrapper
# @addition
# def add_numbers():
#     sum=0
#     print(f"the sum of entered numbers is:{sum}")

# a=12
# b=34
# add_numbers(a,b)



# def deco(func):
#     def wrapper():
#         func()
#         print("Hello")
#     return wrapper

# @deco
# def function_def():
#     print("Function Started")
# function_def()


# #conver name to lower
# def lower(ask_name):
#     def wrapper(name):
#         name=name.lower()
#         ask_name(name)
#     return wrapper
    

# @lower
# def ask_name(name):
#     print(f"my name is {name}")
# name=input("Enter your name :")
# ask_name(name)


# #access verification using decorators 
# def verify(del_user):
#     def wrapper(name):
#         if name=='admin':
#             print("Acess granted")
#             del_user(name)
#         else:
#             print("Access Denied")
#     return wrapper

# @verify
# def del_user(admin):
#     print("deleting user ")
# admin='amin'
# del_user(admin)

# def identity_decorator(identity):
#     def wrapper(FirstName,MiddleName,LastName):
#         FirstName=FirstName.capitalize()
#         MiddleName=MiddleName.capitalize()
#         LastName=LastName.capitalize()
        
#         return identity(FirstName,MiddleName,LastName)
#     return wrapper


# @identity_decorator
# def identity(FirstName,MiddleName,LastName):
#     return f"{FirstName} {MiddleName} {LastName}"
# FirstName='abhilash'
# MiddleName='appi'
# LastName='reddy'
# print(identity(FirstName,MiddleName,LastName))


# def repeat(func):
#     def wrapper():
#         func()
#         func()
#     return wrapper
# @repeat
# def hello():
#     print("Hi")
# hello()


# #Create a decorator that doubles the returned value.

# def double_result(func):
#     def wrapper():
#         result=func()
#         return result*2
#     return wrapper
# @double_result
# def number():
#     return 20
# r=number()
# print(r)

def decorator(func):
    print("1. Decorator function is called")

    def wrapper():
        print("3. Inside wrapper - Before function")
        func()
        print("5. Inside wrapper - After function")

    print("2. Returning wrapper")
    return wrapper


@decorator
def hello():
    print("4. Inside original hello()")


hello()

# def conc(func):
#     def wrapper(fn,mn,ln):
#         fn=fn.capitalize()
#         mn=mn.capitalize()
#         ln=ln.capitalize()
#         return func(fn,mn,ln)
#     print("inside decorator")
#     return wrapper
# @conc
# def name(fn,mn,ln):
#     return f"{fn} {mn} {ln}"

# fn='abhi'
# mn='appi'
# ln='reddy'
# print(name(fn,mn,ln))
    