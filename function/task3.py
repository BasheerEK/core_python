mark=int(input("Enter Your Mark : "))
def grade(mark):
    if mark >= 85 and mark >= 90 :
        return "A Grade"
    elif mark >= 75 and mark >= 85 :
        return "B Grade"
    elif mark >= 65 and mark >= 75 :
        return "C Grade"
    elif mark >= 55 and mark >= 65 :
        return "D Grade"
    else :
        return "Failed !"
    
print(grade(mark))    