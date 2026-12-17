# Run: python drills/warmup_dec16.py C-20 7
import sys # loads the sys module
import re # loads the re module
import sqlite3 # loads the built-in python SQLite module
import argparse # loads the argparse module
from dataclasses import dataclass # loads dataclass from the dataclasses module

print(sys.argv[1]) # prints the argument right after the script in the command line
# W1: C-20
print(int(sys.argv[2]) + 3) # prints the second argument as an integer after adding 3
# W2: 10

pos = list(enumerate(["PO-7", "PO-8"], start=1)) # creates a list of tuples with the first item in each tuple being the count that enumerate gives, starting with 1, and the second item being the string in the list then stores the result in pos
print(pos) # prints the list of tuples stored inside pos
# W3: [(1, 'PO-7'), (2, 'PO-8')]
print(pos[1][0]) # prints only the first item of the second tuple
# W4: 2

m = re.fullmatch(r"BIN=(?P<bin_code>[A-Z]-\d{2}) QTY=(?P<qty>\d+)", "BIN=A-05 QTY=12") # uses a regex pattern to check for a fullmatch in the string then stores the result in m
print(m.group(0)) # prints the entire fullmatch
# W5: BIN=A-05 QTY=12
print(m.group("qty")) # prints the qty named group
# W6: 12
print(m.groups()) # prints a tuple of the named capture groups
# W7: ('A-05', '12')

m2 = re.search(r"PO-(\d+)", "line 4: PO-10052 short") # uses a regex pattern to search for a match in the string then stores the result in m2
print(m2.groups()) # prints a tuple of the capture group
# W8: ('10052',)

m3 = re.fullmatch(r"QTY=(\d+)", "QTY=ten") # uses a regex pattern to look for a fullmatch in the string then stores the result in m3
print(m3 is None) # prints the boolean True since m3 is equal to None
# W9: True

@dataclass # decorator that auto-writes __init__, __repr__, and __eq__
class PutawayLine: # creates a class called PutawayLine
    bin_code: str # field 1: bin_code which is a string
    sku: str # field 2: sku which is a string
    qty: int # field 3: qty which is an integer

line = PutawayLine("C-20", "SKU-2210", 25) # stores the PutawayLine with the values inside line
print(line.qty + 5) # takes the value in qty which is stored inside line then adds 5 and prints the result
# W10: 30

parser = argparse.ArgumentParser() # creates an argument parser and stores it inside parser
parser.add_argument("path") # adds an argument path to parser
args = parser.parse_args(["data/putaway.txt"]) # parses the list and stores a Namespace in args, and the path is read with args.path
print(args.path) # prints the string stored inside the args path
# W11: data/putaway.txt
print(args) # prints the namespace
# W12: C-20 7

conn = sqlite3.connect(":memory:") # opens a database only using RAM
cur = conn.cursor() # conn is the connection and cursor() creates the cursor which is the object that runs SQL on that connection and fetches the rows
cur.execute("CREATE TABLE bins (bin_code TEXT, qty INTEGER)") # creates a table called bins with the following columns and formats: bin_code TEXT, qty INTEGER
cur.executemany("INSERT INTO bins VALUES (?, ?)", [("A-05", 20), ("C-20", 30), ("B-01", 0)]) # inserts the tuples as values into the bins table with the following format: (?, ?)
rows = cur.execute("SELECT bin_code FROM bins ORDER BY qty DESC").fetchall() # creates a list of 1-item tuples with the item being the bin_code and the list is ordered by largest to smallest qty
print(rows) # prints the list of tuples in the correct order
# W13: [('C-20',), ('A-05',), ('B-01',)]
one = cur.execute("SELECT qty FROM bins WHERE bin_code = ?", ("Z-99",)).fetchone() # creates one 1-item tuple with the item being the qty for the row that has a Z-99 bin_code. No matches so the result is None
print(one) # prints None since there was no matching bin_code
# W14: None
count = cur.execute("SELECT COUNT(*) FROM bins").fetchone() # creates a single 1-item tuple with the item being a total count of all the bins which is 3
print(count) # prints the 1-item tuple with the count as the item
# W15: (3,)
conn.close() # closes the connection

# CORRECTIONS:
# W12: Namespace(path='data/putaway.txt') - args only holds what was passed to parse_args