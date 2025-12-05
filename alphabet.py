ch = input("enter a character:")

code = ord( ch )

# Convert lowercase letters to uppercase using bitwise AND with 223
lower_code = code & 223 

# Check if the result lies between "A" (65) and "Z" (90)
if 65<= lower_code <= 90:
    print("It is an alphabet.")
else:
     print("It is not an alphabet.") 