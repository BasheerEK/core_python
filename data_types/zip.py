numbers=[1,2,3,4]
letters=["a","b","c"]

paired=list(zip(numbers,letters))
print(paired)

#iterating
for num,letter in zip(numbers,letters):
    print(f"Number:{num},letter:{letter}")


#unzipping
zipped=zip(numbers,letters)
number_list,letters_list=zip(*zipped)
print(number_list)
print(letters_list)