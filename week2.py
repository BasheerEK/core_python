# Write a program to find the sum of digits of a given number until the sum become a single digit number

n=int(input("Enter the number : "))
sum=0
while(n>0):        
    sum=sum+n%10
    n=n//10

print(sum)   





# Write a program to print 1st n Fibonacci numbers using a recursive function

n=int(input("Enter the number : "))
def fib(n):
    if n==0:
        return 0 
    elif n==1:
        return 1
    else:
        return fib(n-1)+fib(n-2)
print(fib(n))

