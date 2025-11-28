# # 1. Write a Python program to count the number of characters (character 
# frequency) in a string. Sample String : google.com' 
# Expected Result : {'o': 3, 'g': 2, '.': 1, 'e': 1, 'l': 1, 'm': 1, 'c': 1} 
word = input("Enter your word:")
word = (word.lower()).strip( )

lists={}

for i in word:
    if i not in lists:
        lists[i]= 1 
    else :
        lists[i]+=1
print(lists)








