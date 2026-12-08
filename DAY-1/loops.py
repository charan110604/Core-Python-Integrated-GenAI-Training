#while loop
pin = 1234
i = 0
while i < 3:
    user_pin = int(input("Enter your PIN: "))
    if user_pin == pin:
        print("Access granted")
        break
    else:
        print("Incorrect PIN")
        i += 1
else:
    print("Access denied")


# for Loop

string = "123456789"
digit_sum = 0
for digit in string:
    digit_sum += int(digit)
print(digit_sum) 
    