# 5. Write a Python program to add 'ing' at the end of a given string (length should 
# be at least 3). If the given string already ends with 'ing' then add 'ly' instead. If the 
# string length of the given string is less than 3, leave it unchanged. 
# Sample String : 'abc' 
# Expected Result : 'abcing' 
# Sample String : 'string' 
# Expected Result : 'stringly' (ask rohan yesma elif use garna na paune thyo?)

string= input("Enter the string:")

if len(string) >=3 and string[-3:]!="ing":
    print(f"{string}{"ing"}")
elif string[-3:]=="ing":
    print(f"{string}{"ly"}")  
else:
    print(string)

# rohan ko ma vako soln
# string = input("Enter a string: ")
# if len(string) < 3:
#     print(string)
#     exit()
# if string[-3::] != "ing":(difference between double and single colan)
#     new_string = string +"ing"
# else:
#     new_string = string +"ly"

# print(new_string)