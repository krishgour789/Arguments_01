# a = int(input("Enter a Number :"))
# factorial = 1
# for i in range(1,a+1):
#     factorial*=i
# print(factorial)


# to reverse a number

a = 1221
reverse = 0
while a>=0:
    digit = a%10
    reverse=reverse*10+digit
    a=a//10
print(reverse)
