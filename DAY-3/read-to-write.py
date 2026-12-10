# Read text from one file and write it to another file

source_file = "input.txt"
destination_file = "output.txt"

with open(source_file, "r", encoding="utf-8") as source:
    content = source.read()

with open(destination_file, "w", encoding="utf-8") as destination:
    destination.write(content)

print(f"Copied content from {source_file} to {destination_file}")
