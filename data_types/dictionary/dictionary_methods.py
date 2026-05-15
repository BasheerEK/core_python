#accessing methods
student={"name":"john","marks":85,"age":20}
print(student.keys())
print(student.values())
print(student.items())

#acces using get method
print(student.get("marks"))
print(student.get("grade","not available"))

student.update({"marks":90,"grade":"A"})
print(student)

print("name" in student)
print("grade" not in student)