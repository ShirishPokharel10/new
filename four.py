# 4. Write a Python program to get a single string from two given strings, separated 
# by a space and swap the first two characters of each string. 
# Sample String : 'abc', 'xyz' 
# Expected Result : 'xyc abz'
str=input("Enter a string(seperated by ,):").split(',') 
# split le seperate garna lai help garxa, split le (hello , there)lai
#  ["hello","there"] ma change gardinxa

new_str= str[1][:2]+str[0][2:]+ " "+str[0][:2]+str[1][2:]
print("the new string:",new_str)

# When using f-strings (f"...") in Python, you do not 
# need to manually concatenate variables using +. Python handles the string formatting for you.

# rohan ko ma vako soln
# string = input("Enter two strings (seperated by comma as abc,def):  ").split(",")
# # print(string)
# # result = string[1][:2]+ string[0][2:] + " " + string[0][:2] + string[1][2:]
# print(f"{string[1][:2]}{string[0][2:]} {string[0][:2]}{string[1][2:]}")