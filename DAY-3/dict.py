student = {}

name = input("Enter name: ")
age = input("Enter age: ")

student["name"] = name
student["age"] = age
student.setdefault("course", "Python")

print("Student:", student)
print("Name:", student.get("name"))
print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())
