# Week 3

# Develop a menu-driven Python application that allows users to generate patterns and perform mathematical calculations using functions, recursion, and lambda expressions.

# Your program must display the following menu repeatedly until the user chooses to exit:

# 1. Print Pyramid Star Pattern

# 2. Print Inverted Number Pattern

# 3. Calculate Sum of First N Natural Numbers (Recursion)

# 4. Calculate Power of a Number (Lambda)

# 5. Exit



# 1. Pyramid Star Pattern (Function)

#    *

#   ***

#  *****

# *******

# Requirements:

# •        Implement inside a function.

# •        Use loops to generate spacing and stars.

# •        Pattern logic must be dynamic based on user input.

# 2.  Inverted Number Pattern (Function)

# 1234

# 123

# 12

# 1

# Requirements:

# •        Implement in a separate function.

# •        Use nested loops.

# 3. Create a recursive function to compute sum of first n natural numbers

# 4. Use a lambda function to calculate power of a number

menu_text=("Select an option : \n"
"   1.Star Pyramid \n" 
"   2.Inverted Number \n" 
"   3.Sum of First N Natural Numbers \n" 
"   4.Power of a Number \n" 
"   5.Exit \n")


def pyramid(n):
    for i in range(n):
        print(" " * (n-i-1) + "*" * (2*i+1))
    return n    

def inverted(n):
    for i in range(n,0,-1):
        for j in range(i,0,-1):
            print(j,end=" ")
        print()    

def sum(n):
    if n==0 :
        return 0
    else :
        return n + sum(n-1)
    
def power(n):
    return (lambda x : x*x)(n)


while True:
    a=int(input(menu_text))

    if a==1:
        n=int(input("Enter the number of rows : "))
        pyramid(n)
        
    elif a==2:
        n=int(input("Enter the number of rows : "))
        inverted(n)
    elif a==3:
        n=int(input("Enter the number : "))
        print(sum(n))
    elif a==4:
        n=int(input("Enter the number : "))
        print(power(n))
    elif a==5:
        break
    else :
        print("Invalid Input")