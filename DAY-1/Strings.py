# Working with strings

text = "  Python Programming  "

print("Original:", text)
print("Without spaces:", text.strip())
print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("Replaced:", text.replace("Python", "Java"))
print("Length:", len(text))
print("Sliced:", text[2:8])
print("Word count:", len(text.strip().split()))
