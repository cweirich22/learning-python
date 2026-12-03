# Run: python drills/warmup_dec03.py
# Thursday Dec 3 warm-up. Write your prediction after every label (W1, W2, ...) BEFORE running the file.

import re # loads the re module
import sqlite3 # loads the SQL module
from dataclasses import dataclass # loads dataclass form the dataclasses module


def short_qty(ordered, received): # creates a function called short_qty with two parameters called ordered and received
    print(ordered - received) # prints ordered minus received


def short_qty_r(ordered, received): # creates a function called short_qty_r with two parameters called ordered and received
    return ordered - received # returns ordered minus received


a = short_qty(20, 15) # runs the short_qty function with 20 and 15 then prints ordered minus received
# W1: 5
print(a) # prints None as there was no return in the short_qty function
# W2: None
b = short_qty_r(20, 15) # runs the short_qty_r function with 20 and 15 then uses return to store ordered minus received inside b
print(b) # prints the return of short_qty_r(20, 15) which is 5
# W3: 5
print(short_qty_r(9, 9) + 1) # prints the return of short_qty_r(9, 9) which is 0 plus 1
# W4: 1


@dataclass # tells python to auto-write __init__, the readable print, and == for the class below
class POLine: # creates a class called POLine which will be the blueprint of one PO Line
    po: str # field 1: po which is expected to be a string
    sku: str # sku which is expected to be a string
    ordered: int # ordered which is expected to be an integer
    received: int # received which is expected to be an integer

    def short(self): # creates a method called short with a parameter called self
        return self.ordered - self.received # returns the integer of ordered minus received


line = POLine("PO-55012", "SKU-1042", 12, 9) # constructs one PO Line with values that fill in the fields in order
print(line) # prints the POLine instance named line
# W5: POLine(po='PO-55012', sku='SKU-1042', ordered=12, received=9)
print(line.short()) # prints the return of the short method on line
# W6: 3

conn = sqlite3.connect(":memory:") # opens a database only using RAM
cur = conn.cursor() # the cursor sends SQL and holds the result
cur.execute("CREATE TABLE receipts (po TEXT, sku TEXT, received INTEGER)") # creates a table called receipts with the following columns and formats: (po TEXT, sku TEXT, received INTEGER)
cur.executemany( # inserts every tuple into receipts which will create three rows of values
    "INSERT INTO receipts VALUES (?, ?, ?)",
    [("PO-55012", "SKU-1042", 9), ("PO-55012", "SKU-2210", 4), ("PO-55013", "SKU-1042", 6)],
)
total = cur.execute("SELECT SUM(received) FROM receipts").fetchone() # fetches a 1-item tuple of the sum of received in receipts
print(total) # prints the 1-item tuple of the sum of all received in receipts
# W7: (19,)
print(total[0]) # prints the first item in the 1-item tuple which is the sum
# W8: 19
rows = cur.execute("SELECT sku FROM receipts WHERE po = ? ORDER BY sku DESC", ("PO-55012",)).fetchall() # creates a list of 2 tuples of skus where the po matches PO-55012 then they are ordered from largest to smallest sku
print(rows) # prints the list of tuples
# W9: ('SKU-2210', 'SKU-1042')
print(len(rows)) # counts the number of items in the tuple then prints the result
# W10: 2

m = re.fullmatch(r"PO-(\d{5})", "PO-55013") # creates a regex pattern that must fullmatch the string with the result being assigned to m
print(m.groups()) # prints a tuple of the caputure group
# W11: ['55013']
print(m.group(1) + "1") # prints the first capture group string then joins the string 1 to the end
# W12: '550131'

counts = {"SKU-1042": 3, "SKU-2210": 7, "SKU-0551": 3} # creates a dictionary then assigns it to counts
ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])) # sorts the items in the counts dictionary based on the values with an inverted sign in smallest to greatest order then tiebreakers based on the keys alphabetically smallest to largest
print(ranked[:2]) # only prints the first two pairs in the dictionary in the sorted order
# W13:[('SKU-2210', 7), ('SKU-0551', 3)]

# CORRECTIONS:
# W9: [('SKU-2210',), ('SKU-1042',)] - fetchall() puts each tuple into a list rather than combining each select into a single tuple
# W11: ('55013',) - groups returns a tuple with all the different capture groups, not multiple tuples in a list
# W12: 550131 - prints no quotes since this is a string
