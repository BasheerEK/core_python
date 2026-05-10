a=int(input("Enter the first number : "))
b=int(input("Enter the second number : "))
c=int(input("Select an option : \n"
"   1.Addition \n" 
"   2.Subtraction \n" 
"   3.Multiplication \n" 
"   4.Division \n"))

def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b

if c==1:
    print(f"sum of {a} and {b} is {add(a,b)}")
elif c==2:
    print(f"difference of {a} and {b} is {sub(a,b)}")
elif c==3:
    print(f"product of {a} and {b} is {mul(a,b)}")
elif c==4:
    print(f"quotient of {a} and {b} is {div(a,b)}")
else : 
    print("Invalid Input")   

