# # 3. Write a Python program to get a string from a given string where all 
# # occurrences of its first char have been changed to '$', except the first char itself. 
# # Sample String : 'restart' 
# # Expected Result : 'resta$t'(ask rohan yesma if use garna napaune thyo?)
string =input("Enter the string:")
string = string.lower()
first= string[0]
if string.count(first)>1:
   new_string= string[1:].replace( first,'$')
#    new_string = new_string.replace("$",first,1)
   print('The new string is',first+new_string)

#rohan ko ma vako soln
# str1 = input('Enter any string: ')
# first = str1[0]
# str1 = str1.replace(first,"$")
# new_str = str1.replace("$",first,1)
# print(new_str)