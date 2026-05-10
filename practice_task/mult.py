# multiplication table
val=int(input("Enter the number to be multiplied : "))
for i in range(1,11):
    while val<10:
        print(f"{i} * {val} = {i*val}")
        i += 1
        break        
