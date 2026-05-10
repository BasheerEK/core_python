price=int(input("Enter the price without tax : "))

def calculate_total(price,tax=5):
    total=price+(price*tax/100)
    return total
print(f"Total cost including tax is {calculate_total(price)}")