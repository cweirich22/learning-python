# Run: python drills/warmup_dec07.py PO-55012 DOCK-3
import re # loads the re module
import sqlite3 # loads the SQL module
import sys # loads the sys module

m = re.search(r"PO-(\d{5})", "Received PO-55013 at DOCK-2") # creates a regex pattern which is then searched on the string with the result stored in m
print(m.groups()) # prints a tuple of the groups in the regex
# W1: [('55013',)]
print(m.group(1)) # prints the string from first capture group
# W2: ('55013',)
sku = ("SKU-0442",) # assigns the tuple to sku
print(sku) # prints the sku which has a tuple stored inside
# W3: ('SKU-0442',)
print(sku[0]) # prints the string of the first index in the tuple
# W4: SKU-0442
print(repr(sku[0])) # prints the repr of the string, which shows the quotes, unlike plain print
# W5: 'SKU-0442'
conn = sqlite3.connect(":memory:") # opens a database only using RAM
conn.execute("CREATE TABLE receipts (sku TEXT, received INTEGER)") # creates a table called receipts with the following columns and formats: sku TEXT, received INTEGER
conn.executemany("INSERT INTO receipts VALUES (?, ?)", [("SKU-1042", 8), ("SKU-2210", 3), ("SKU-1042", 4)]) # inserts a list of tuples into the receipts table with the values being in this format: (?, ?). one tuple per row
rows = conn.execute("SELECT sku FROM receipts WHERE received > ? ORDER BY received DESC", (2,)).fetchall() # selects the sku for the row where received is greater than 2 then ordering each sku based on received in largest to smallest
print(rows) # prints all the sku as a list of 1-item tuples in the correct order
# W6: [('SKU-1042',), ('SKU-1042',), ('SKU-2210',)]
total = conn.execute("SELECT SUM(received) FROM receipts WHERE sku = ?", ("SKU-1042",)).fetchone() # fetches a single 1-item tuple of the sum of all received for the rows where sku is equal to SKU-1042
print(total) # prints the 1-item tuple of the result stored in total
# W7: (12,)
print(total[0]) # prints just the first item in the tuple
# W8: 12
def short_qty(ordered, received): # creates a function called short_qty with two parameters called ordered and received
    print(ordered - received) # prints ordered minus received
x = short_qty(12, 9) # prints the result of 12 minus 9 with None stored in x (no return line)
# W9: 3
print(x) # prints what is stored in x which is None
# W10: None
print(sys.argv[1]) # prints the first argument as a string with no quotes
# W11: PO-55012
print(len(sys.argv)) # prints the integer of the length of the sys.argv which has one script and two arguments
# W12: 3
def check(qty): # creates a function called check with a parameter called qty
    if qty < 0: # checks if qty is less than 0
        raise ValueError(f"bad qty: {qty}") # if True, then raise ValueError with the f string message including qty
    return qty # if False, return qty
try: # try the check function with -4 as the qty, this raises the ValueError and prints caught 
    check(-4) # runs the check function on -4 qty
except ValueError: # if ValueError raises then its the exception
    print("caught") # prints the string if ValueError was raised
# W13: caught

# CORRECTIONS:
# W1: ('55013',) - groups() puts each find into a single tuple, not a list of tuples. no brackets
# W2: 55013 - prints whats inside the first group which is a string. the terminal output will be plain text of the string with no quotes
