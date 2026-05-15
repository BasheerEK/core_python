#provide answer find the sum of all elemenrts in a list
lst=[2,6,8,9,7,5,3,2,4,6]
total=sum(lst)
print(f"Sum of all elements is {total}")

#find the average of list elements
length=len(lst)
print(f"average is {total/length}")

#remove duplicate elements from the list 

num=set(lst)
num1=list(num)
print(num1)        


#merge two lists
lst_new=["apple","banana","orange"]
print(lst + lst_new)

#find the second largest element in a list

lst.sort()
print(f"Second largest number is {lst[-2]}")

#find even and odd numbers from the list 
sample=[]
sample1=[]
for i in lst:
    if i % 2 == 0 :
        sample.append(i)
    else :
        sample1.append(i)
print(f"List of even numbers is {sample} and List of odd numbers is {sample1}")        

#create a new list containing squares of elements

sqr=[]
for i in lst:
    c = i*i
    sqr.append(c)
print(sqr)    

#Find common elements between two lists
 
list1=[1,2,3,4,5,6]
list2=[4,5,6,7,8,9]
list3=[]
for item in list1:
    if item in list2:
        list3.append(item)
print(list3)

# Find the index position of an element

print(lst.index(4))

#rotate a list to left by one position (output[2,3,4,5,1])
num=[1,2,3,4,5]
print(num[1:]+num[:1])