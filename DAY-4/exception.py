print("Test-1")
print("Test-2")
print("Test-3")
var = 120
try:
    print(VAR)
except Exception as eobj:
    print(eobj)
else:
    print(var+100)
finally:
    print(f'Var value is:{var}')
print("Test-4")
print("Test-5")
try:
    fobj = open('invalidFile','r')
except Exception as eobj:
    print(eobj)
else:
    for var in fobj:
        print(var)

print("End of the line")