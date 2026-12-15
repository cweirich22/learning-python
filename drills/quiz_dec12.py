# Run: python drills/quiz_dec12.py
import argparse # loads the argparse module
import re # loads the re module
import sqlite3 # loads the built-in python SQLite module
from dataclasses import dataclass # loads dataclass from dataclasses module

@dataclass # decorator that auto-writes __init__, __repr__, and __eq__
class POLine: # creates a class called POLine
    po: str # field 1: po which is a string
    sku: str # field 2: sku which is a string
    ordered: int # field 3: ordered which is an integer
    received: int # field 4: received which is an integer

line = POLine("PO-10051", "SKU-2210", 30, 24) # stores the POLine with the values inside line
print(line.ordered - line.received) # prints ordered minus received from the POLine
# A1: 6
print(line) # prints the POLine with the values
# A2: POLine(po='PO-10051', sku='SKU-2210', ordered=30, received=24)

received = {"SKU-3301": 12, "SKU-1042": 0, "SKU-0990": 12} # stores a dictionary inside received
print(sorted(received)) # prints a sorted list of the keys in received
# A3: ['SKU-0990', 'SKU-1042', 'SKU-3301']
print(sorted(received.items())) # prints a sorted list of (sku, qty) tuples
# A4: [('SKU-0990', 12), ('SKU-1042', 0), ('SKU-3301', 12)]
ranked = sorted(received.items(), key=lambda pair: (-pair[1], pair[0])) # creates a sorted list of (sku, qty) tuples with the sorting based on largest to smallest qty and sku A-Z tiebreaker
print(ranked) # prints the sorted list of tuples stored inside ranked
# A5: [('SKU-0990', 12), ('SKU-3301', 12), ('SKU-1042', 0)]
print(ranked[-1][1]) # prints only the second item of the last tuple in the sorted list
# A6: 0

print(list(enumerate(["PO-1", "PO-2"], start=1))) # prints a list of (count, PO) tuples with the count starting at 1
# A7: [('PO-1', 1), ('PO-2', 2)]

m = re.search(r"DOCK-(\d+) BIN-(\w\d-\d\d)", "arrived DOCK-12 BIN-B1-03 at 09:15") # uses a regex pattern to search for a match in the string, the result is stored in m
print(m.groups()) # prints a 2-item tuple of the capture groups
# A8: ('12', 'B1-03')
m2 = re.search(r"SKU-(\d{4})", "short SKU-1042 x5") # uses a regex pattern to search through the string for a match then stores the result in m2
print(m2.groups()) # prints a tuple of the capture groups which will be a 1-item tuple
# A9: ('1042',)
print(m2.group(0)) # prints the whole match
# A10: 1042

conn = sqlite3.connect(":memory:") # opens a database only using RAM
cur = conn.cursor() # creates a cursor object from the connection, which runs the SQL and fetches the rows
cur.execute("CREATE TABLE receipts (po TEXT, sku TEXT, qty INTEGER)") # creates a table called receipts with the following columns and formats: po TEXT, sku TEXT, qty INTEGER
cur.executemany("INSERT INTO receipts VALUES (?, ?, ?)", [("PO-10051", "SKU-2210", 24), ("PO-10052", "SKU-1042", 40), ("PO-10052", "SKU-2210", 6)]) # inserts the tuples in the list as rows on the tables with the values being in the format: (?, ?, ?)
print(cur.execute("SELECT sku FROM receipts WHERE po = ? ORDER BY sku", ("PO-10052",)).fetchall()) # fetches a list of 1-item tuples which is the sku for the rows where the po is equal to PO-10052, ordered by sku A-Z
# A11: [('SKU-1042',), ('SKU-2210',)]
print(cur.execute("SELECT SUM(qty) FROM receipts WHERE sku = ?", ("SKU-2210",)).fetchone()) # fetches a 1-item tuple where the item is a sum of all qty where the sku is equal to SKU-2210
# A12: (30,)
print(cur.execute("SELECT qty FROM receipts WHERE po = ?", ("PO-99999",)).fetchone()) # fetches a 1-item tuple where the po is equal to PO-99999 which theres no matches, so the result is None rather than a tuple
# A13: None
print(cur.execute("SELECT qty FROM receipts WHERE po = ?", ("PO-99999",)).fetchall()) # fetches a list of 1-item tuples with the item being the qty for the rows where the po is equal to PO-99999, no matches to the list is empty
# A14: []
conn.close() # closes the connection

parser = argparse.ArgumentParser() # creates an argument parser using argparse and assigns it to parser
parser.add_argument("path") # adds a path argument to parser
args = parser.parse_args(["data/receipts.txt"]) # parses the lsit as if it was the command line
print(args.path) # prints the path argument
# A15: data/receipts.txt

def total_received(rows): # creates a total_received function with a parameter called rows
    total = 0 # stores 0 in total
    for qty in rows: # loops through each qty in rows
        total += qty # adds the qty to the total
    print(total) # prints the total

z = total_received([24, 6]) # prints the total after running the list through the total_received function, None is stored inside z since theres no return in the function
# A16: 30
print(z) # prints what's stored in z which is None
# A17: None

# CORRECTIONS:
# A7: [(1, 'PO-1'), (2, 'PO-2')] - enumerate is the first item and then the string as the second item
# A10: SKU-1042 - capture group 0 prints the entire match while 1 prints only the first capture group