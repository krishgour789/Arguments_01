#  # What is arguments ?
# Arguments are the values that you pass to a function when you call it or invoke it. They are used to provide 
# input data to the function so that it can perform its task. Arguments can be of various types>
'''
def even(num):
    if num%2==0:
        return True
    else:
        return False
print(even(4))'''

# Types of Arguments
# 1> Default Arguments
# 2> keyword Arguments
# 3> Variable Length Arguments
# 4> Positional Arguments


# 1> Default Arguments
# Default arguments are the arguments that assume a default values if a value is not provided in the function 
# call for that argument.

# def greet(name="Guest"):
#     print("hello" ,name)
# greet()
# greet("rohan")
# greet("Krish")


'''def add(a,b=5):
    return a+b
print(add(2))''' # here b will take default value 5

# 2 > keyword Arguments
# keyword arguments are the arguments that are passsed to a function by explicityly naming each paramenter and
# specifying a values. this allows you to pass arguments in any order and makes the codes more readable>
'''def person(name,age):
    print("My name is",name , "and my age is",age)
person(age=22,name ="Krish")'''

# def intro(name,age):
#     print(f"My name is {name} and my age is {age}")
# intro(age=22,name="Krish")




# 3 > Variable length Arguments
# Variable length arguments allow you to pass a variable number of arguments to a function . there is 
# two types of variable length arguments
# 1> *args (non keyword arguments)
# 2> **kwargs (keyword arguments)

# *args → allows multiple positional arguments.
# **kwargs → allows multiple keyword arguments.   
'''def student(*args,**kwargs):
    print("a",args)
    print("b",kwargs)
student(1,2,3,name="Krish",age=22)'''

# 4 > Positonal arguments
# These are arguments passed to a function in the correct order (position matters).
# The first value goes to the first parameter, the second to the second, and so on

'''def add(a,b):
    return a+b
print(add(3,4))'''


#________________________DOCTYPE_______________
# def even(num):
#     """This Function gives even numbers """
#     if num%2==0:
#         print("Even Number")
#     else:
#         print("Odd Number")
# print(even(2).__doc__)



# The return statement in Python is used to exit a function and send a value back to the caller. 
# When a function reaches a return statement, it terminates and returns the specified value. 
# If no value is specified, the function returns None by default.

# def add(a, b):
#     return a + b

# result = add(3, 4)
# print(result)  # Output: 7


# def intro(name):
#     return f"My name is {name}"
# # a=list(intro(name="Krish"))
# print(intro(name="krish"))


# x = 10
# def do_d():
#     y=5
#     print(y)
#     print(x)
# do_d()
# print(x)
# print(y)


# cube = list(map(lambda x:x,range(1,11)))
# print(cube)

sqaure=list(map(lambda x:x**2,range(10)))
print(sqaure)