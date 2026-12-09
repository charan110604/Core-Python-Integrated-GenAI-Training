values = (10, 3.14, True, "Python", 10)

print("Tuple:", values)
for value in values:
	print(f"{value!r}: {type(value).__name__}")

print("Count of 10:", values.count(10))
print("Index of 'Python':", values.index("Python"))

s1 = ("Alice", 18)
s2 = ("Bob", 20)
s3 = ("Charlie", 19)
students = [s1, s2, s3]
print("List of tuples:", students)


