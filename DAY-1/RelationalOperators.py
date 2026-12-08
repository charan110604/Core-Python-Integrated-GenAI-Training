"""Demonstrate Python operators using simple user input."""

a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))
c = float(input("Enter first decimal number: "))
d = float(input("Enter second decimal number: "))
word = input("Enter a word: ")
other_word = input("Enter another word: ")
ready = input("Are you ready? (yes/no): ").lower() == "yes"

# Arithmetic operators
print("\nArithmetic operators:")
print("int +, -, *, /, //, %, **:", a + b, a - b,
      a * b, a / b, a // b, a % b, a ** b)
print("float +, -, *, /:", c + d, c - d, c * d, c / d)
print("unary +, -, string +, string *:", +a, -a,
      word + " " + other_word, word * 2)

# Comparison, logical, identity, and membership operators
print("\nComparison operators:")
print("==, !=, >, <, >=, <=:", a == b, a != b, a > b, a < b, a >= b, a <= b)
print("Logical ready and True:", ready and True)
print("Logical ready or False:", ready or False)
print("Logical not ready:", not ready)
print("Membership in, not in:", other_word in word, other_word not in word)

# Bitwise operators apply to integers
print("\nBitwise operators (&, |, ^, ~, <<, >>):",
      a & b, a | b, a ^ b, ~a, a << 1, a >> 1)

