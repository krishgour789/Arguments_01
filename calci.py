# num1 = int(input("Enter a Nummber :"))
# num2 = int(input("Enter a Nummber :"))
# c = int(input("'1' for add ,'2' for sub, '3' for  multi, '4' for multi"))
# if c==1:
#     print(f"The Sum {num1} and {num2} is {num1+num2}")
# elif c==2:
#     print(f"The sub {num1} and {num2} is {num1-num2}")
# elif c==3:
#     print(f"The multi {num1} and {num2} is {num1*num2}")
# if c==4:
#     print(f"The divide {num1} and {num2} is {num1/num2}")
# else:
#     print("Tu Gourav GAndu hai")


# print("Hello Python")

# Program 2
# Write a Python program to do arithmetical operations addition and division.

# Addition
# num1 = float(input("Enter the first number for addition: "))
# num2 = float(input("Enter the second number for addition: "))
# sum_result = num1 + num2
# print(f"sum: {num1} + {num2} = {sum_result}")


# Program 3
# Write a Python program to find the area of a triangle.
 # Input the base and height from the user
'''base = float(input("Enter the length of the base of the triangle: "))
height = float(input("Enter the height of the triangle: "))
# Calculate the area of the triangle
area = 0.5 * base * height
 # Display the result
print(f"The area of the triangle is: {area}")'''

# Input two variables
'''a = input("Enter the value of the first variable (a): ")
b = input("Enter the value of the second variable (b): ")
# Display the original values
print(f"Original values: a = {a}, b = {b}")
# Swap the values using a temporary variable
temp = a
a = b
b = temp
 # Display the swapped values
print(f"Swapped values: a = {a}, b = {b}")'''


# import random
# print(f"Random number: {random.randint(1, 10)}")

# import calendar
# year = int(input("Enter year"))
# month = int(input("Enter month"))
# cal = calendar.month(year,month)
# print(cal)

# year = int(input("Enter a  year"))
# if (year%400==0) and (year%100==0):
#     print("{0} is a leap year".format(year))
# elif(year%4==0) and(year%100!=0):
#     print('{0} is a leap year'.format(year))
# else:
#     print("{0} is not a leap yaer".format(year))

# num = int(input("Enter a Number :"))
# flag = False
# if num == 1:
#     print("{0} is not a Prime Number".format(num))
# else:
#     if num>1:
#         for i in range(2,num):
#             if num%i==0:
#                 flag= True
#                 break
# if flag:
#     print(f"{num} is not a prime number")
# else:
#     print(f"{num} Prime Number")


# n = int(input("Enter a Number :"))
# a,b=0,1
# print("Fibonacci series")
# for i in range(n):
#     print(a,end=" ")
#     a,b=b,a+b

# a = 153
# order = len(str(a))
# sum = 0
# temp = a
# while temp>0:
#     digit = temp%10
#     sum = sum +digit **order
#     temp = a// 10
# if a==sum:
#     print("is a armstrong")
# else:
#     print("not an armstrong")













# num = int(input("enter a Number "))
# temp = num
# sum = 0
# order = len(str(num))
# while temp>0:
#     digit = temp %10  # remove the last
#     sum +=digit ** order
#     temp //=10
# if(sum==num):
#     print(f"{num} is a armstrong Number")
# else:
#     print(f"{sum} is not a armstrong number")


# n = int(input("Enter a Number :"))
# sum = 0
# for i in range(1,n+1):
#     sum+=i
# print(f"The sum is {sum}")

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# 🔹 Find HCF (Euclidean Algorithm)
# x, y = a, b
# while y:
#     x, y = y, x % y
# hcf = x

# # 🔹 Find LCM using formula
# lcm = (a * b) // hcf

# print("HCF:", hcf)
# print("LCM:", lcm)

# # print(20%20)
# char = str(input("Enter a Character :"))
# print("The ASCII VAlues of ",char, "is",ord(char))


# def cube(n):
#     if n<=0:
#         return 0
#     else:
#         total = sum([i**3 for i in range(1,n+1)])
#         return total
        
# n = int(input("Enter a Number :"))
# if n<=0:
#     print("The cube is Zero, Enter a Valid Number ")
# else:
#     result = cube(n)
#     print("The Answer is", result)


# n = int(input("Enter a Number "))
# org = n
# reverse = 0
# while n>0:
#     digit = n%10
#     reverse=reverse*10+digit
#     n //=10
# print(reverse)

# a = str(input("Enter a name"))
# vowel = "AEIOUaeiou"
# if a in vowel:
#     print("Wow , Its Vowel")
# else:
#     print("Uff , Its Consonent" )

# a = int(input("Enter a Number :"))
# temp = a
# sum = 0
# order = len(str(a))
# while temp>0:
#     digit =temp%10
#     sum+=digit**order
#     temp //=10
# if sum==a:
#     print(f"WOW YAAR,{a} ye armstrong hai ")
# else:
#     print(f"nahi apn glt hai")

n = int(input("Enter a Number :"))
a,b=0,1
count=0
for i in range(n):
    print(a,end=" ")
    a,b=b,a+b  