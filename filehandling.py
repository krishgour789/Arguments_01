# _________________File Handling______________________________
# File handling means working with files (create, read, write, update, delete) using Python.
# Python provides a built-in function open() for this.

''' To open the file we use open function'''
'''file=open("kp.txt","r")'''

'''Opening a file'''
# file = open("kp.txt","w")
# file.write("Hello Krish , This is me !")
# file.close

# > if you want to add any content without deleting

'''file = open("kp.txt","a")
file.write("This is the new content my Brother!")
file.close

'''


'''Reading a File'''
# file = open("kp.txt","r")
# print(file.read())
# file.close

# 4. Closing a File

# Always close after use:
# file.close()

# Or use with statement (auto closes file):
# with open("kp.txt", "r") as file:
#     data = file.read()
#     print(data,end=" ")
# file closed automatically here
'''
Other Useful Operations

Check file position → file.tell()
Move cursor → file.seek(position)
Delete a file (using os module):'''

# import os
# os.remove("kp.txt")
'''Summary of File Handling Operations:

Open → open()

Read → read(), readline(), readlines()

Write → write(), writelines()

Append → "a" mode

Close → close() or with open()

Delete → os.remove()'''




# What is exception handling in file operations?
'''
try:
    file = open("data.txt","r")
    b=file.read()
    print(b)
    file.close
except FileNotFoundError:
    print("This file is not avialbe and firstly make the file")'''


a = int(input("enter a number :"))
reverse = 0
while a>=0:
    digit = a%10
    reverse=reverse*10+digit
    a=a//10
print(reverse)


# Take input from the user
# num = int(input("Enter a number: "))
# reverse = 0

# while num > 0:
#     digit = num % 10        # get last digit
#     reverse = reverse * 10 + digit  # add digit to reverse number
#     num = num // 10         # remove last digit

# print("Reversed number:", reverse)
# Types of functions in Python

# 1. Built-in functions: Provided by Python (e.g., print(), len(), type())
# 2. User-defined functions: Created by the user using def keyword

'''# Example of a user-defined function
def greet(name):
    print(f"Hello, {name}!")

greet("Alice")

# 3. Lambda functions: Anonymous, single-expression functions
square = lambda x: x * x
print(square(5))
'''


imp