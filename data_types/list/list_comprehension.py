# Example
numbers=[x for x in range(10)]
print(numbers)

# Even numbers
even_numbers=[x for x in range(10) if x % 2 == 0]
print(even_numbers)

# Odd numbers
odd_numbers=[x for x in range(10) if x % 2 != 0]
print(odd_numbers)

# Nested loop
matrix=[[x for x in range(3)] for y in range(3)]
print(matrix)

# list flattening 
nested=[[1,2],[3,4],[5,6]]
flat=[num for sublist in nested for num in sublist]
print(flat)

# Character vowels
vowels=[char for char in "hello world" if char in "aeiou"]
print(vowels)

# multiple
special_numbers=[x for x in range(50) if x% 2 == 0 and x % 5 == 0]
print(special_numbers)

# Function within Comprehension
def square(x):
    return x * x

squares=[square(x) for x in range(5)]
print(squares)