# Run: python drills/warmup_dec14.py
import re # loads the re module
import sqlite3 # loads pythons built-in SQLite database module
from dataclasses import dataclass # loads dataclass from the dataclasses module

@dataclass # decorator that auto-writes the __init__, __repr__, and __eq__
class Pick: # creates a class called Pick
    order: str # field 1: order which is a string
    sku: str # field 2: sku which is a string
    qty: int # field 3: qty which is an integer

p = Pick("ORD-5521", "SKU-0442", 6) # creates a Pick with values then stores it inside p
print(p) # prints the class along with the values
# W1: Pick(order='ORD-5521', sku='SKU-0442', qty=6)
print(p.sku) # prints just the sku value in p 
# W2: SKU-0442

m = re.search(r"TOTE-(\d{5})", "scan TOTE-08812 at pack 2") # uses a regex pattern to search for a match in the string then stores the result in m
print(m.groups()) # prints a tuple of all the capture groups which is just one
# W3: ('08812',)
print(m.group(1)) # prints just the first capture group
# W4: 08812

shorts = {"SKU-7701": 4, "SKU-0442": 9, "SKU-1300": 4} # stores a dictionary inside shorts
print(sorted(shorts)) # prints a list of skus with all them in sorted order
# W5: [('SKU-0442', 'SKU-1300', 'SKU-7701')]
ranked = sorted(shorts.items(), key=lambda pair: (-pair[1], pair[0])) # creates a list of tuples sorted by values from largest to smallest with the key as the tiebreaker
print(ranked[0]) # prints the first tuple in the list 
# W6: ('SKU-0442', 9)
print(ranked[1][0]) # prints just the key in the second tuple in the ranked list
# W7: SKU-1300

conn = sqlite3.connect(":memory:") # opens a database only using RAM
cur = conn.cursor() # creates a cursor to send the SQL and store the result
cur.execute("CREATE TABLE picks (sku TEXT, qty INTEGER)") # creates a table called picks with the following columns and formats: sku TEXT, qty INTEGER
cur.executemany("INSERT INTO picks VALUES (?, ?)", [("SKU-0442", 6), ("SKU-7701", 2), ("SKU-0442", 3)]) # inserts the 2-item tuples as values in the picks table with the following format: (?, ?)
print(cur.execute("SELECT COUNT(*) FROM picks WHERE sku = ?", ("SKU-0442",)).fetchone()) # fetches a single tuple that has the count of all rows where sku = SKU 0442
# W8: (2,)
print(cur.execute("SELECT sku FROM picks WHERE qty < ? ORDER BY sku", (5,)).fetchall()) # creates a list of 1-item tuples with the item being the sku for each row with a qty less than 5, ordered by sku smallest to largest alphabetically
# W9: [('SKU-0442',), ('SKU-7701',)]
print(cur.execute("SELECT qty FROM picks WHERE sku = ?", ("SKU-9999",)).fetchall()) # creates a empty list as there are no rows that match the sku to SKU-9999
# W10: []
conn.close() # closes the connection

z = print("PO-10088") # prints the string but stores None inside z
# W11: PO-10088
print(z) # prints what's stored inside z which is None
# W12: None

def log_short(ordered, received): # creates a function called log_short with two parameters called ordered and received
    print(ordered - received) # prints ordered minus received

y = log_short(20, 14) # prints ordered minus received and stores None inside 
# W13: 6
print(y) # prints what's stored inside y which is None
# W14: None


# CORRECTIONS:
# W5: ['SKU-0442', 'SKU-1300', 'SKU-7701'] - prints just the strings in the list, no tuples
