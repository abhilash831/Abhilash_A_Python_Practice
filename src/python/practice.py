 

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


#Decorators 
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


#check if it is an alphs or not 
# chara='b'
# if ord(chara) in range(ord('a'),ord('z')+1):
#     print("is a alpha")
# else:
#     print("not an alpha")




#Check whether a number is divisible by both 5 and 11.

# num=int(input("Enter a number"))
# if num%5==0 and num%11==0 :
#     print("divisible by both")
# else:
#     print("no")

#Check whether a number is a multiple of both 3 and 7.

# num=int(input())
# if num %3 ==0  and num %7==0:
#     print("yes")
# else:
#     print("no")

#Check whether a number lies between 50 and 100.

# num=int(input())
# if num>=50 and num<=100:
#     print("yes")
# else:
#     print("NO")




#Check whether a character is a digit.

# c = input("Enter a character: ")

# if len(c) == 1 and '0' <= c <= '9':
#     print("yes")
# else:
#     print("no")

# num = input()

# if num.isdigit():
#     print("valid number")
# else:
#     print("invalid")

#Check whether a number is a three-digit number.\

# num=-23
# if (num<-99 and num>=-999) or (num>99 and num<=999):
#     print("yes")
# else:
#     print('no')


# c=0
# while c!=5:
#     print(c)
#     c+=1
# print(4 != 4)



# s='shjfkhskjgh'
# rs=''
# for item in s:
#     rs=item+rs
# print(rs)

# int('ch')

#how to flaten a nested list


# list1=[1,2,5,2,5,2,4]
# dup=[]
# for i,item in enumerate(list1):
#     if item in list1[i+1:]:
#         dup.append(item)
# print(dup)

# listd=[1,2,2,4,63,6,3,6,3]
# list1=[x for x in listd if listd.count(x)>1]
# print(list1)


# #sum of positive integers
# number=123445
# # numbers=str(number)
# # list1=[]
# # for item in numbers:
# #     list1.append(int(item))
# # print(list1)
# # sum=0
# # for item in list1:
# #     sum=sum+item
# # print(sum)

# list1=list(map(int,str(number)))
# print(list1)





# #Sum of digits
# number=123456
# len=len(str(number))
# i=0
# sum=0
# while i<=len:
#     sum=sum+(number%10)
#     number=number//10
#     i+=1
# print(sum)

# print(12345%10)
# print(12345//10)

# number=123456
# sum=0
# while number!=0:
#     sum=sum+(number%10)
#     number=number//10
# print(sum)


# def reverse_number(n):
    
# n=12345
# rev_n=''
# while n!=0:
#     rev_n=rev_n+str(n%10)
#     n=n//10
# print(rev_n)

#other method
# n=12345
# rev_n=0
# # while n!=0:
# #     rev_n=rev_n+(n%10)
# #     rev_n=rev_n*10
# #     n=n//10 
# while n!=0:
#     num=n%10
#     rev_n=rev_n*10+num
#     n=n//10
# print(rev_n)

#remove prime numbers from list 
# list1=[1,2,3,4,5,6]
# list2=[]
# for item in list1:
#     if item<2:
#         continue
#     for j in range(2,item):
#         if item%j==0:
#             break
#     else:
#         list2.append(item)
# print(list2)


#convert string to upper case

# s='abhilash'
# u=''
# for item in s:
#     u=u+chr((ord(item)-32))
# print(u)


#convert string to lower case

# s='ABHILASH'
# l=''
# for item in s:
#     l=l+chr(ord(item)+32)
# print(l)

# #usecase of *args
# def add_all(*numbers):
#     sum=0
#     for i in numbers:
#         sum+=i
#     return sum
# print(add_all(2,3,2,4,3,2,4))

# #usecase of **kwargs
# def student_details(clas, **kwargs):
#     # Initialize the dictionary with the mandatory positional argument
#     details = {"Class": clas}
    
#     # Correctly loop through the keyword arguments provided by the user
#     for key, value in kwargs.items():
#         details[key] = value
        
#     return details

# # Calling the function
# student1 = student_details(10, age=21, ph='234115124')
# student2 = student_details(10, age=22, ph='235245124')

# # Printing with a valid newline string separating the two students
# print(student1, "\n", student2)



# dict1={
#     'name':'abhi',
#     'age':21
# }
# print(dict1.popitem())


# #dictionary comprehention

# dict1={x:x**2 for x in range(10) if x%2==0}
# print(dict1)

# # Transform an Existing Dictionary 
# dict1={
#     'name':'abhi',
#     'age':'twenty two'
# }
# dict_upper={x:y.upper() for x,y in dict1.items()}
# print(dict_upper)

# #Reverse Keys and Values
# dict1={
#     'name':'abhi',
#     'age':'twenty two',
#     'color':'Brown'
# }
# dict_value_key={k:v for v,k in dict1.items()}
# print(dict_value_key)



#Accessing nested dictionary using for loop
# company = {
# 	"DataEngineering": {
# 		"TeamA": {
# 			"emp1": "Rahul",
# 			"emp2": "Priya"
# 		},
# 		"TeamB": {
# 			"emp3": "Arjun",
# 			"emp4": "Sneha"
# 		}
# 	},
# 	"DataScience": {
# 		"TeamC": {
# 			"emp5": "Kiran",
# 			"emp6": "Anjali"
# 		},
# 		"TeamD": {
# 			"emp7": "Vikram",
# 			"emp8": "Neha"
# 		}
# 	}
# }
# for department,team in company.items():
#     print(department)
#     for team , employee in team.items():
#         print(team)
#         for employee,names in employee.items():
#             print(employee,":",names)


# #.update(other_dictionary)
# profile = {"name": "Bob", "status": "Active"}
# new_data = {"name": "Inactive", "location": "Texas"}

# profile.update(new_data)
# print(profile)  
# # Output: {'name': 'Bob', 'status': 'Inactive', 'location': 'Texas'}

age=int(input("Enter you age"))
try:
    if age<18:
        raise ValueError
except ValueError:
    print("Under age can't vote")