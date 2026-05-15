# 1.Generate squares of numbers from 1 to 10 using list comprehension

def square(x):
    return x * x
squares=[square(x) for x in range(1,11)]
print(squares)

# 2.Extract all vowels from the string 'Python Programming is fun!'.

Vowels=[char for char in "Python Programming is fun!" if char in "aeiou"]
print(Vowels)

# 3.Filter out even numbers froma list of integers from 1 to 20

even_numbers=[x for x in range(1,21) if x % 2 == 0]
print(even_numbers)

# 4.negative and positive numbers and change negative into 0

lst=[-5,-9,-4,-2,-1,2,6,7,9,4,8,3]
new_list=[x if x > 0 else 0 for x in lst]
print(new_list)

# 5.Multiplication of 5
result=[5 * i for i in range(1,11)]
print(result)