# Factorial of a Number Write a Python program that calculates the factorial of a given number using a for loop.
# n=int(input("Enter the number :"))
# fact=1
# for i in range(1,n+1):
#     fact*=i
# print(fact)

# Prime Number Check Write a Python program that checks if a given number is prime or not using a for loop.
# n=int(input("Enter the number :"))
# fact=1
# sqrt=n**0.5
# factor = [] #iteration is reduce when we change the numner in square root 
# for i in range(1,n):
#     if n%i==0:
#      factor.append(i)
#      print(i)
# print(factor)
# for i in range(2,int(sqrt)+1):
#     if n%i==0:
#         print("the number not prime")
#         continue
#     else:
#         print("The number is prime")

# Print Fibonacci Sequence Write a Python program that prints the first N numbers in the Fibonacci sequence using a for loop.

a=0
b=1
n=int(input("Enter the number :"))
f_list=['']*n
print("empty string:",f_list[0])
f_list[0] = 0
f_list[1] = 1
print(f_list)
for i in range(2,n):
    print(i)
    f_list[i]=f_list[i-1] + f_list[i-2] 
    print(f_list)
    # c= f_list[i-1] + f_list[i-2]
    # f_list.append(c)
    print(f_list)






