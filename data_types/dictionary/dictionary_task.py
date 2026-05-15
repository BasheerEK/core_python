#create a dictionary to store student names and their marks. update the marks for one student and retrievde another students marks using get() metho

student={
    "Bob":80,
    "Alice":90,
    "Sunil":95
}

print(student)

student.update({"Bob":92})
print(student)

print(student.get("Alice"))

