import math

# Take integer input
n = int(input("Enter an integer: "))

# Count number of digits (ignore sign if negative)
digits = len(str(abs(n)))

if digits == 1:
    # Single-digit: print square
    print("Square:", n ** 2)

elif digits == 2:
    # Two-digit: print square root
    print("Square Root:", math.sqrt(n))

elif digits == 3:
    # Three-digit: print cube root
    print("Cube Root:", n ** (1/3))

else:
    print("Invalid")
