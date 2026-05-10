#fibonacci 

n=int(input("Enter the value : "))
a,b=0,1
if n == a :
    print(a)
elif n == b :
    print(b)    
elif n < 0 :
    print("Please enter a positive number ! ")    
else :    
    print(a)
    print(b)
    for i in range(2,n+1):
        c=a+b
        print(c)
        a=b
        b=c

