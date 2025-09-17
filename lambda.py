# max_num = lambda a,b:a if a>b else b
# print(max_num(12,20))

# a = [1,2,3,4,5,6,7,8,9]
# sum = list(filter(lambda x:x%2==0,a))
# print(sum)

# from functools import reduce
# a = [1,2,3,4,5,6,7,8,9,10]
# fun = reduce(lambda x,y:x*y,a)
# print(fun)

# import keyword
# a = keyword.kwlist
# print(a)

# class student:
#     def __init__(self,name,age):
#         self._name=name
#         self.__age=age
#     def show(self):
#         print(f"My name is {self._name} and my age {self.__age}")
# obj = student("Krish",21)
# obj.show()




num = int(input("enter a Number "))
temp = num
sum = 0
order = len(str(num))
while temp>0:
    digit = temp %10  # remove the last
    sum +=digit ** order
    temp //=10
if(sum==num):
    print(f"{num} is a armstrong Number")
else:
    print(f"{sum} is not a armstrong number")