data = []

for entry_number in range(1, 4):
	entry = {
		"id": input(f"Enter ID for entry {entry_number}: "),
		"name": input(f"Enter name for entry {entry_number}: "),
		"config": input(f"Enter config for entry {entry_number}: "),
	}
	data.append(entry)

print("Dictionaries:", data)
print("Type:", type(data))

# Find a value using its key.
key = "name"
for entry in data:
	if key in entry:
		print(f"Value for '{key}':", entry[key])
	else:
		print(f"Key '{key}' was not found.")



