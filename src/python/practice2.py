# num1,num2=input().split()
# print(num1+num2)
# a ='a'
# print(float(a))

# print(1 and 3 and 5)

# c=5
# print(c++)

# #taking even numbers in a list by using the higher order functions

# list1=[1,2,3,4,5,6,7]
# even_list=filter(lambda x: x%2==0 , list1)
# print(list(even_list))



# #create one dictonary with two key value pairs
# #and change value of the first key in dictonary

# dict1={
#     'name':'Abhi',
#     'age':22
# }
# dict1['name']='Akash'
# print(dict1)


# #create class and demonstrate object to that classs

# class Dog:
#     def __init__(self,breed):
#         self.breed=breed
#     def type(self):
#         print(f"I am a {self.breed}")
# dog1=Dog('lab')
# dog1.type()
# print(dog1.breed)
# Dog.type(dog1)


# #count the particular occurences of the word?
# str.count('word')

# #can you write the program to reverse a string without pre function
# word='sgsgsgw'
# rev=''
# for c in word:
#     rev=c+rev
# print(rev)


# #raising custom errors 
# age=int(input("Enter your age:"))
# try:
#     if age<18:
#         raise ValueError
# except ValueError:
#     print("Age should be greated then 18")
# else:
#     print(f"I am {age} years old and eligible to vote")

# age=int(input("Enter your age:"))
# if age <18:
#     raise ValueError("Age should not be less then 18")