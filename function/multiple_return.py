a=int(input("Enter the first value : "))
b=int(input("Enter the second value : "))

def calculate(a,b):
    return a+b,a-b,a*b,a/b
print(calculate(a,b))