# # when we do the we are creating a list of 200 values at a time and this takes up some memory
# def numbers():
#     list1=[]
#     i=1
#     while i < 201:
#         list1.append(i)
#         i+=1
#     return list1
# print(numbers())

# #if i want to add 10 to all the numers in the list we do:
# list_add=[x+10 for x in numbers()]
# print(list_add)
# #this creates 200 more values for a list that takes up more memory .

# insted of generateing all the values at a time using return we can use generators 

# def generate_numbers():
#     i=1
#     while i<201:
#         yield i
#         i+=1
# num=generate_numbers()
# for number in generate_numbers():
#     print(next(num))

#generator is a special funciton that uses yeild insted of return , and it produces only one value at a time and produce the next values only when requested using the next() and yeild remembers the previous state so it resumes from it previouly paused.
# we use generators because they are memory effiecient , unlike return which store the entire sequence in the memory , but generator produces  only the current values and the state .
# when a generator is returned the generator obj is returned , and when it is returened it doesn't execute the funciton body immedialty , it executes only when the next( ) is called. 
#next() is used to retreive the next value from a generator , everytime next() is called it will execute from the previous state 
#when next is called after all the values are executed , then "StopIteration " is printed 
def generate_numbers():
    yield 1
    yield 2
    yield 3
print(generate_numbers())
numbers=generate_numbers()

print(next(numbers))
print(next(numbers))
print(next(numbers))

for number in generate_numbers():
    print(number)


