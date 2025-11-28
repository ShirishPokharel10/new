# a=input("Enter your name:")
# b=int(input("Enter your age:"))
# c=float(input("Enter your marks:"))

# print(type(a))
# print(type(b))
# print(type(c))


# a = float(input("Enter first number:"))
# b = float(input("Enter second  number:"))

# print(a>=b)
# sum= a+b
# d= sum/2
# print("The average of two number is:",d)

# d=int(input("Enter the side of:"))

# area= d*d


# print("The area of the square is:",area)
"""Length of str"""
# name = input("Enter your name:")
# print(len(name))
"""Counting the character"""
# a="Thi$ i$ the search for $ $ign"
# print(a.count("$"))

"""Grade"""
# marks= int(input("Enter the marks:"))

# if(marks >= 90):
#     grade = "A"
# elif(marks >= 80 and marks< 90):
#      grade = "B"
# elif(marks >= 70 and marks< 80):
#      grade ="C"
# else:
#     grade= "D"

# print("your grade is:",grade)
"""Odd and Even number """
# number=int(input("Enter the number:"))

# if(number%2==0):
#     print("The enterd number is even")
# else:
#     print("You have enterd odd number ")
# """Gretest of 3 number """
# a= int(input("Enter the number a:"))
# b= int(input("Enter the number b:"))
# c= int(input("Enter the number c:"))

# if(a>=b and a>=c):
#     print("number a is greater",a)
# elif(b>=c):
#     print("number b is greater",b)
# else:
#      print("number c is greater",c)


"""Multiple of seven"""
# a= int(input("Enter the number a:"))

# if(a%7==0):
#     print("The number is multiple of 7")
# else:
#     print("The number is not multiple of 7")

# a= "Book"
# print(a[:100])


"""Lists[] """
# Marks=[45,67,87,89,5,46]
# print(Marks[5])

# a="shirish"
# print(a[6])
# movies=[]
# mov1=input("Enter your fav movie1:")
# mov2=input("Enter your fav movie2:")
# mov3=input("Enter your fav movie3:")

# movies.append(mov1)
# movies.append(mov2)
# movies.append(mov3)

# print(movies)


# test=[1,2,1]
# tes=test.copy()
# tes.reverse()
# if(test==tes):
#     print("the give list is palindrom")
# else:
#     print("the give list is not  palindrom")

# grade=["A","B","A","C","D","A","G","A"]
# grade.sort()
# print(grade)

# a=(1,2,3)
# b=(4,)
# print(id(a))
# print(id(b))
# c= a+b
# print(c,id(c))

"""Set and dictionary"""

# meaning={
#     "cat": "a small animal",
#     "table":["a piece of furniture","list of figure and data"],
#     "dog": "a small animal"
    
#     }
# print(meaning)



# subjclass={"python","java","c++","python","javascript","java","python","java","c++","c"}
# print("Total number of class are",len(subjclass))

# nub={9,10,38,float(9.0)}
# print(nub)

# c={}
# a=input("Enter your sub 1")
# b=int(input("Enter your marks:"))
# a1=input("Enter your sub 1")
# b1=int(input("Enter your marks:"))
# a2=input("Enter your sub 1")
# b2=int(input("Enter your marks:"))
# c[a]=b
# c[a1]=b1
# c[a2]=b2

# print(c)
   # elif word[1]== "E" or "e":
    #     print("You have guessed correct")
    # elif word[2]== "S" or "s":
    #     print("You have guessed correct")
    # elif word[3]== "T" or "t":
    #     print("You have guessed correct")


"""Hangman game"""
# word= "test"
# length= len(word)
# print("The length of your word is",length)
# max_tries=6
# # print(word[0])
# gussed_word=["_"]*len(word)
# # print(gussed_word)
# for i in range(max_tries):
#     ch=input("Enter the character: ")
#     idx=int(input("Enter the place you want to place this character 'eg:0,1,2' :"))
#     max_tries-=1
#     if word[idx]==ch:
#      print(ch)
#      gussed_word[idx]=ch
#      print(str(gussed_word))
#      print("You have guessed correct")
#     else :
#         print("OOPS! try again ")




"""loop"""
# i=1
# a=2
# while i<=10:
#     mul=a*i
    
#     print("Multiplication of",a,mul)
#     i+=1

# l=(1,4,5,67,89,200,290)
# x=67
# idx=0
# while idx<len(l):
#     if l[idx]==x:
#         print("found",idx)
#         break
#     else:
#         print("Finding..")
#     idx+=1
    

# l=[1,4,5,67,89,200,290]
# x=67
# for val in l:
#     print(val)
# n=5
# fac=1
# for i in range(1,n+1):
#  fac*=i

# print(fac)

""""""
# word= "test"
# length= len(word)
# print("The length of your word is",length)
# max_tries=6
# # print(word[0])
# gussed_word=["_"]*len(word)
# # print(gussed_word)
# for i in range(max_tries):
#     ch=input("Enter the character: ")
#     idx=int(input("Enter the place you want to place this character 'eg:0,1,2' :"))
#     max_tries-=1
#     if word[idx]==ch:
#      for length in word:
#         print(ch)
#      print(ch)
#      gussed_word=ch
#      print(str(gussed_word))
#      print("You have guessed correct")
#     else :
#         print("OOPS! try again ")


"""Function"""
# function to find the average of 3 numbers
# def avg_three(a,b,c):
#     avg= a+b+c/3
#     return(avg)

# print(avg_three(3,6,9))
# l=[3,6,7,9,2,4,7]
# cities=["this","is","cities"]
# def ulist(list):
#     print(len(list))

# def ulist1(list):
#     for i in list:
#      print(i,end=" ")

# ulist1(l)
# ulist1(cities)

# fectorial on n
# def fact_n(n):
#     fact=1
#     for i in range(1,n+1):
#      fact*=i
#     print(fact)

# fact_n(6)

# def covt_f(AD):
#     conNP=AD*138
#     print(conNP)

# covt_f(8)


# def OE(n):
#     if n%2==0:
#         print("even")
#     else:
#         print("Odd")

# OE(6)

# def sum_cal(n):
#     sum=n*(n+1)/2
#     print(sum)

# sum_cal(5)
# n=int(input("enter a number "))
# sum=0
# for i in range(1,n+1):
#     sum+=i
# print(sum)

"""recursive function"""
# def sum_cal(n,sum=0):
#     if n>=1:
#         sum+=n
#         # print(sum)
#         return sum_cal(n-1,sum)
#     return sum
# print(sum_cal(2))

# def natural_sum(n):   
#     if n == 1:        
#         return 1    
#     return n+natural_sum(n-1)

# print(natural_sum(2))

# def add(a, b, sum):
#     a + b
#     print(sum)
#     return sum


# add(5, 6, sum=0)



# def fibo_cal(n):
    
#     if n==0:
#         return 0
#     elif n==1:
#       return 1
#     else:
#        return(list(fibo_cal(n-1)+fibo_cal(n-2)))
    

# fibo_cal(5)


# with open("practice.txt",'r') as f:
#     data=f.read()
# a=data.replace("java","python")
# print(a)

# with open("practice.txt",'w') as f:
#     f.write(a)
"""oop"""

# class student:
#     def __init__(self,name,marks): #constraction 
#         self.name=name
#         self.marks=marks
#     def avg(self):
#         for val in self.marks:
#             sum=0
#             sum+=val
#             avg= sum/3
#         print("Hi",self.name,"your avg marks is",avg)


# s1=student("tony",[93,34,55])
# s1.avg()


# class circle:
#     def __init__(self,radius):
#         self.radius=radius
        
#     def area(self):
#         area= 3.14*self.radius**2
#         return area
#     def perimeter(self):
#         perimeter=2*3.14*self.radius
#         return perimeter
    

# c1=circle(6)
# print(c1.area())
# print(c1.perimeter())

# class employee:
  
#     def __init__(self,role, department,salary):
#         self.role=role
#         self.department=department
#         self.salary= salary
    
#     def showdetail(self):
#         print("this is show details")
#         print("role",self.role)
#         print("department",self.department)
#         print("salary",self.salary)

# class engineer(employee): inheritance
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#         super().__init__("engineer","IT",75000)


# eng1= engineer("Rahul",28)   
# e1=employee("engineer","engineering",40000)
# eng1.showdetail()
# e1.showdetail()


# class order:
#     def __init__(self,item, price):
#         self.item=item
#         self.price=price
#     def __gt__(self,o2):
#         return self.price >= o2.price

# o1=order("lays",50)
# o2=order("kitkat",500)

# print(o1>o2)

# class here:
#     def notin():
#         name="shirish"
#         print(name)

# h=here()
# h.notin()

class Employee:
    raise_amt= 1.04
    def __init__(self, first,last,amount):
        self.first=first
        self.last = last
        self.amount=amount
    def amount_raise(self):
        self.amount= int(self.amount*self.raise_amt)
    #classmethod
    @classmethod
    def raise_amount(cls,amount):
        cls.raise_amt= amount

    @staticmethod
    def is_workday(day):
        if day.weekday ==5 or day.weekday==6:
            return False
        return True

emp_1=Employee('Aman','Rai',40000)
emp_2=Employee('Suman','Poudel',90000)

print(Employee.raise_amt)
print(emp_1.raise_amt)
print(emp_2.raise_amt)




Employee.raise_amount(1.05)

print(Employee.raise_amt)
print(emp_1.raise_amt)
print(emp_2.raise_amt)

import datetime
my_date = datetime.date(2025,6,26)

print(Employee.is_workday(my_date))


#inheritance 

# class devloper(Employee):
#     raise_amt= 1.01
#     def __init__(self, first,last,amount,program):
#         super.__init__(self, first,last,amount) #Employee.__init__(self, first,last,amount)
#         self.program= program


# dev_1 = devloper("Ram","Shresth",50000,"Java")
# dev_2 = devloper("Ram1","Shresth1",60000, "Python")

# print(dev_1.amount)
# dev_1.amount_raise()
# print(dev_1.amount)


word = "   shirish   "
w= word.strip( )
print("Print W:",w)
