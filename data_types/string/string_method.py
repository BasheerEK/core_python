word=" python programming "
print(word.upper())#change the string to upper case
print(word.lower())#change the string to lower case
print(word.title())#change the starting letter and all starting letters after a space is capital

wrd="python programming"
print(wrd.capitalize())#capitalise only the first letter
print(word.swapcase())#if the string is lower case it swaps to upper case , or if upper swaps to lower

#remove white spaces
print(word.strip())#removes white spaces from both sides
print(word.lstrip())#removes white spaces from left sides
print(word.rstrip())#removes white spaces from right sides


#Validation methods
txt="hello123"
print(txt.isalnum())#check the string is alpha numeric 
print(txt.isalpha())#check the string is alpbhabetic 
print(txt.isdigit())#check the string is numeric
print(txt.isspace())#check the string is space or not
print(txt.startswith("h"))#checks the string starts with the given string or not
print(txt.endswith("3"))#checks the string ends with the given string o

#find and replace
print(word.find("p"))#find the index of given string from the main string
print(word.rfind("p"))#find the index of given string from the right side from the main string
print(word.replace("python","java"))#replace the python by java in the string

#split and join
lst=word.split()#splits the string as list
print(lst)
lsst=" ".join(lst)#join the string using what is given in the " "
print(lsst)


#formatting
name="Alice"
age=25
#using format()
print("My name is {} and i am {} years old".format(name,age))
#using f-strings
print(f"My name is {name} and i am {age} years old")


#looping
wrds="python"
for x in wrds:
    print(x)