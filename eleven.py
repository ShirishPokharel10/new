# 11. Write a Python program to count the occurrences of each word in a given 
# sentence. 
string = input("Enter a string:").split(" ")
list={}
for char in string:
    if char not in list:
        list[char]=1
    else:
        list[char]+=1
print(list)

# .split(" ")
# The split() function breaks a string into a list of words, using the specified delimiter — in this case, a space " ".

# So:

# python
# Copy
# Edit
# "Hello world from Python".split(" ")
# → ['Hello', 'world', 'from', 'Python']





# rohan ko soln
# string = input("Enter a sentence: ").split(" ")
# lists = {}
# for word in string:
#     if word not in lists:
#         lists[word] = 1
#     else:
#         lists[word] +=1
# print(lists)