 

# str_list=['a', 'b', 'c', 'd', 'e']
# string1=str(str_list)
# print(string1)

# str_list=['a', 'b', 'c', 'd', 'e']
# single_string=''.join(str_list)
# print(single_string)

# dic1={'a':1, 'b':2, 'c':3}
# if 'c' in dic1:
#     print('c is a key in the dictionary')

# i=0
# while i<5:
#     print(i,end=' ')
#     i+=1
#     print(i+1,end=' ')


# list1=list(map(int,input().split()))
# print(f"this is a list {list1}")

# print(float("3.14"))
# print(type(float("3.14")))

# a=10
# b=10
# c=a
# print(a is b)
# print(a is b)
# print(b is c)

# num1,num2=map(int,input("Enter two numbers separated by space:").split())
# operation=input("Enter the operation you want to perform (+,-,*,/):")
# match operation:
#     case "+":
#         print(f"the sum of {num1} and {num2} is {num1+num2}")
#     case "-":
#         print(f"the difference of {num1} and {num2} is {num1-num2}")

# while True:
#     password=input("Enter a password:")
#     if password=="appi831":
#         print("Password is correct")
#         break
# for i in range(1, 4):
#     for j in range(1, 4):
#         print(i, j)

# for i in range(11,16):
#     for j in range(1,11):
#         print(f"{i} x {j} = {i*j}")



#Check if a string is a palindrome or not
# char=input("Enter a character:")
# palin=''
# for c in range(len(char)-1,-1,-1):
#     palin+=char[c]
# if char==palin:
#     print(f"{char} is a palindrome")    

# f=open("text1.txt",'r')
# print(f.read())
# f.close()

# with open("geography_questions.txt",'r') as f:
#     for line in f:
#         if line.startswith('Answer'):
#             with open("dummy.txt",'a') as a:
#                 a.write(line)

# def outer():
#     print("This is an outer function ")
#     def inner():
#         print("This is an inner function ")
#     return inner()  
# something=outer()
# something()

# def add_topings(func):
#     def wrapper():
#         print("toppings added ")
#         func()
#     return wrapper



# @add_topings
# def icecream():
#     print("icecream")
# icecream()


#decorator example 


# def make_upper(func):
#     def wrapper(name):
#         name=name.upper()
#         return func(name)
#     return wrapper


# @make_upper
# def add_name(name):
#     print(f"You have entered { name}")

# add_name('abhilash')



#another example of decorator 



# def greater_first(func):
#     def wrapper(a,b):
#         if a<b:
#             a,b=b,a
#         return func(a,b)
#     return wrapper


# @greater_first
# def sub(a,b):
#     return a-b
# @greater_first
# def div(a,b):
#     return a/b

# print(sub(2,21))
# print(div(24,144))


#another ex of decorator

# c=0
# d=0
# def oper(func):
#     def wrapper(a,b):
#         c= a+b
#         d=a-b
#         return func(c,d)
#     return wrapper

# @oper
# def calc(c,d):
#     print(f" SUM OF THE 2 VALUES {c}AND DIFF OF THE BOTH VALUES{d}",c,d)
# calc(10,2`0)