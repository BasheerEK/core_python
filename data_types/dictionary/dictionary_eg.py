my_dict={"name":"Alice","Age":25,"City":"New York"}
print(my_dict)
print(type(my_dict))


#accessing element
print(my_dict["name"])

#Adding
my_dict["year"]=2025
print(my_dict)


my_dict.update({"place":"clt"})
print(my_dict)

#modifying
my_dict["Age"]=20
print(my_dict)

#Removing
my_dict.pop("Age")
print(my_dict)

del my_dict["year"]
print(my_dict)

my_dict.popitem()
print(my_dict)

my_dict.clear()
print(my_dict)

