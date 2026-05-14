lst=[1,2,3,4,2,"red","blue","green"]

# print(lst)
# print(type(lst))
# print(lst[5])
# print(lst[-1])
# print(lst[1:5])
# print(lst[2:])
# print(lst[:5])
# print(lst[-5:-2])
# print(len(lst))
# print(lst+["fruits",25])
# print("vegetables" not in lst)
# print(lst*2)

#add element to list
# lst.append("vegetables")
# lst.insert(4,5)
# lst.extend(["apple","orange",6])
# print(lst)

#remove element from the list
# lst.remove(6)
# lst.pop() #removes the last element as default
# lst.pop(5)
# lst.clear()
# print(lst)

#sorting 
# fruits=["banana","apple","orange","strawberry"]
# fruits.sort()
# print(fruits)

# numbers=[2,3,9,8,7,1,0,6,8,5,54,4,5,8,5,52]
# print(sorted(numbers))


#other
# print(lst.index("red"))
# print(lst.count(2))
# lst.reverse()
# print(lst)


#nested list
# picnic_bags=[["sandwich","juice"],["chips","soda"],["cookies","milk"]]
# print(picnic_bags[2][1])
# print(picnic_bags[2][0])

#Reversed nested list
numbers=[12,45,3,67,23]
numbers.reverse()
largest=max(numbers)
smallest=min(numbers)

print("Reversed List : ",numbers)
print("Largest Number : ",largest)
print("Smallest Number : ",smallest)