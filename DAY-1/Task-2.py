value = input("Enter a value: ")

try:
    number = float(value)
    print("Arithmetic result:", number + 2)
except ValueError:
    print("Input is not a number.")
