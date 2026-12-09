# Run: python drills/warmup_dec09.py
import re # loads the re module
import sqlite3 # loads the SQL module

on_hand = {"B-07": 12, "A-02": 30, "C-11": 0} # creates a dictionary with 3 key value pairs and assigns it to on_hand
for bin_code in sorted(on_hand): # loops through each key in alphabetic order
    print(bin_code, on_hand[bin_code]) # prints the key and the value for that instance as a string
# W1-W3 (3 lines): 
# ('A-02', 30)
# ('B-07', 12)
# ('C-11', 0)
for bin_code, qty in sorted(on_hand.items()): # loops through each bin_code and qty pair and sorts them based on the keys in on_hand
    if qty == 0: # checks if the qty is equal to 0
        print(f"EMPTY {bin_code}") # if True, print f string with the key
# W4: EMPTY C-11
print(sorted(on_hand)) # prints a sorted on_hand dictionary using alphabetical key order then puts each key into a list
# W5: {'A-02': 30, 'B-07': 12, 'C-11': 0}
print(on_hand["A-02"]) # prints the value that has the matching key
# W6: 30

m = re.fullmatch(r"PO-(\d{5})", "PO-30117") # creates a regex pattern then checks the string for a fullmatch which there is
print(m.groups()) # prints a tuple of the capture groups
# W7: ('30117',)
print(m.group(1)) # prints the first capture group as plain text
# W8: 30117

result = print("SCAN OK") # assigns the print to result which prints SCAN OK
# W9: SCAN OK
print(result) # Nothing is stored in result to this prints None
# W10: None

conn = sqlite3.connect(":memory:") # opens a database using only RAM
conn.execute("CREATE TABLE stock (sku TEXT, qty INTEGER)") # creates a table called stock which hasthe following columns and formats: sku TEXT, qty INTEGER
conn.executemany("INSERT INTO stock VALUES (?, ?)", [("SKU-0101", 5), ("SKU-0202", 9)]) # inserts the tuples as rows in the following format: (?, ?)
row = conn.execute("SELECT qty FROM stock WHERE sku = ?", ("SKU-0202",)).fetchone() # selects qty where the sku is equal to SKU-0202. fetchone grabs a single tuple
print(row) # prints the selected qty in row
# W11: (9,)
rows = conn.execute("SELECT sku FROM stock WHERE qty > ? ORDER BY sku DESC", (100,)).fetchall() # selects all the sku where qty is greater than 100 then creates a list of 1-item tuples. no matches
print(rows) # prints an empty list as zero rows match a qty greater than 100
# W12: []

def check_qty(q): # creates a function called check_qty with a parameter called q
    if q < 0: # checks if q is less than 0
        raise ValueError(f"negative qty: {q}") # if True, raise ValueError with the message f string q
    return q * 2 # if False, return q multiplied by 2

try: # try to run -3 as an argument in check_qty function which will raise ValueError which will print negative qty: -3
    print(check_qty(-3)) # runs check_qty function with -3 argument, VALUEError is raised so this skips to the except
except ValueError as err: # once ValueError is raised as err, proceed
    print(err) # prints the ValueError message f string with q
# W13: negative qty: -3

# CORRECTIONS:
# W1: A-02 30 - prints the key and value as a string
# W2: B-07 12 - prints the key and value as a string
# W3: C-11 0 - prints the key and value as a string
# W5: ['A-02', 'B-07', 'C-11'] - sorted makes a list then adds each key as an item