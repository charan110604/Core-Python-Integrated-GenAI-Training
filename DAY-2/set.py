def read_set(prompt):
	values = input(prompt).strip()
	return set(values.split()) if values else set()


first_set = read_set("Enter elements of the first set, separated by spaces: ")
second_set = read_set("Enter elements of the second set, separated by spaces: ")

print("Union:", first_set | second_set)
print("Intersection:", first_set & second_set)
print("Difference (first - second):", first_set - second_set)
