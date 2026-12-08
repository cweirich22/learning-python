# Run: python drills/warmup_dec05.py
loc = "BIN-0715" # assigns a string to loc
print(loc) # prints the string as plain text
# W1: BIN-0715
print((loc,)) # prints a 1-item tuple with loc as the first item
# W2: ('BIN-0715',)
print([loc]) # prints a 1-item list holding loc
# W3: ['BIN-0715']
code = "04420" # assigns a string to code
print(code) # prints the string as plain text
# W4: 04420
print(int(code)) # prints code converted into an integer, this drops the leading 0
# W5: 4420