filename = input("Enter the file name to read: ")

try:
	with open(filename, "r", encoding="utf-8") as file:
		contents = file.read()
		print(contents)
except FileNotFoundError:
	print("Error: file not found.")
except OSError as error:
	print(f"Error reading file: {error}")
