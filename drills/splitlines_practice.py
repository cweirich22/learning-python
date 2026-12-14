# Run: python drills/splitlines_practice.py
output = "HEADER\nSKU-1 A1 0 5\nSKU-2 A2 3 5\n2 of 4 done.\n" # assigns a string with newlines to output
lines = output.splitlines() # splitlines is used on output which splits the lines based on \n and removes it then assigns the result to lines
print(lines) # prints the list in lines
# S1: ['HEADER', 'SKU-1 A1 0 5', 'SKU-2 A2 3 5', '2 of 4 done.']
print(len(lines)) # prints the length of the list in lines 
# S2: 4
print(lines[0]) # prints the first item in the lines list
# S3: HEADER
print(lines[-1]) # prints the last item in the lines list
# S4: 2 of 4 done.
print(lines[1].startswith("SKU-1")) # checks if the second item starts with the string
# S5: True
print(lines[2].startswith("SKU-1")) # checks if the third item starts with the string
# S6: False