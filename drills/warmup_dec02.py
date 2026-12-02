# Run: python drills/warmup_dec02.py
import re # loads the re module
import sqlite3 # loads the SQL module
from dataclasses import dataclass # loads dataclass from the dataclasses module

conn = sqlite3.connect(":memory:") # opens a database only using RAM
conn.execute("CREATE TABLE receipts (po TEXT, sku TEXT, received INTEGER)") # creates a table called receipts with the following columns and format: po TEXT, sku TEXT, received INTEGER
conn.executemany( # insert all the values in the (?, ?, ?) format using the list of tuples with one tuple per row
    "INSERT INTO receipts VALUES (?, ?, ?)",
    [("PO-55012", "SKU-1042", 10), ("PO-55013", "SKU-2210", 8), ("PO-55014", "SKU-1042", 4)],
)
total = conn.execute("SELECT SUM(received) FROM receipts").fetchone()[0] # gets the sum of all received from receipts table then fetches the first index of the 1-item tuple
print(total) # prints the sum of all received
# W1: 22
print(total + 1) # prints the sum of all received plus 1 
# W2: 23
row = conn.execute("SELECT SUM(received) FROM receipts WHERE sku = ?", ("SKU-1042",)).fetchone() # selects the sum of received from receipts table for each row that matches SKU-1042
print(row) # prints the 1-item tuple 
# W3: (14,)
none_row = conn.execute("SELECT po FROM receipts WHERE sku = ?", ("SKU-9999",)).fetchone() # selects the po's from receipts where the sku matches SKU-9999
print(none_row) # prints None
# W4: None

bins = ["B12", "B3", "A7"] # creates a list of strings then assigns it to bins
print(sorted(bins)) # prints the list of strings sorted from alphabetically smallest to largest
# W5: ['A7', 'B12', 'B3']
print(sorted(bins, key=len)) # sorts the list based on the length of each string from smallest to largest with a tiebreaker keeping the original order in the list
# W6: ['B3', 'A7', 'B12']


@dataclass # tells python to auto-write __init__, then readable print, and == for the class below
class Receipt: # creates a class called Receipt which will be the blueprint for one receipt
    po: str # field 1: po which is expected to be a string
    sku: str # field 2: sku which is expected to be a string
    received: int # field 3: received which is expected to be an integer


r = Receipt("PO-55012", "SKU-1042", 10) # constructs one receipt with values that fill the fields in order
print(r) # prints the Receipt instance named r
# W7: (po='PO-55012', sku='SKU-1042', received=10)
print(r.sku) # prints just the value of sku
# W8: SKU-1042
print(r.received * 2) # prints just the value of received after multiplying it by 2
# W9: 20

m = re.fullmatch(r"(PO-\d{5})", "PO-55012") # creates a regex pattern to look for a fullmatch on the string which puts it in a capture group then assigns the result to m
print(m.groups()) # prints a 1-item tuple of the capture group in m
# W10: ('PO-55012',)
print(re.fullmatch(r"PO-\d{5}", "PO-55012 ")) # looks for a fullmatch of the regex pattern on the string which has an extra space at the end os the result is None
# W11: None


def total_short(ordered, received): # creates a functionc alled total_short with two parameters called ordered and received
    print(ordered - received) # prints the result of ordered minus received


x = total_short(12, 10) # calls total_short, which prints 12 minus 10 during the call, then returns the value if there is a return
# W12: Function is stored but not used so there is no output
print(x) # prints the function with the parameters which will print ordered - received and then print another line None as there is no return in the function
# W13: 2 and None

# CORRECTIONS:
# W7: Receipt(po='PO-55012', sku='SKU-1042', received=10) - forgot to include the class name at the beginning once again
# W12: 2 - the function is called on which has a print statement so it gets printed
# W13: None - The functions print was already called but with no return the result is None