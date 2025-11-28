# 10. Write a Python program to remove the characters which have odd index 
# values of a given string. 
string= input("Enter a string:")
new_string = " "
for index ,char in enumerate(string ):
    if index %2 ==0:
        new_string=new_string+char

print(new_string)


#  enumerate(string)
# The enumerate() function takes an iterable (like a string,
#  list, or tuple) and returns pairs of (index, value).

# For example:

# python
# Copy
# Edit
# string = "hello"
# list(enumerate(string))
# Output: [(0, 'h'), (1, 'e'), (2, 'l'), (3, 'l'), (4, 'o')]



#rohan ko soln
# string = input("Enter a string: ")
# new_string = ""
# for index, char in enumerate(string):
#     if index %2 == 0:
#         new_string = new_string+char
# print(new_string)  