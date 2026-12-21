# Run: python drills/warmup_dec18.py data/po_lines.txt SKU-0420
import sys # loads the sys module
import re # loads the re module
import sqlite3 # loads the built-in python SQLite module
import argparse # loads the argparse module

print(sys.argv[1]) # prints the first argument after the script
# W1: data/po_lines.txt
print(len(sys.argv)) # prints the length of the script plus the two arguments after
# W2: 3 

parser = argparse.ArgumentParser() # creates an argument parser using argparse and assigns it to parser
parser.add_argument("path") # adds the argument path to parser
args = parser.parse_args(["data/receipts.txt"]) # adds the string in the list as a path argument to parser then stores it in args
print(args) # prints Namespace with the path 
# W3: Namespace(path='data/receipts.txt')
print(type(args).__name__) # prints the type of args as a string by using .__name__
# W4: list

shorts = {"SKU-5866": 4, "SKU-0420": 9, "SKU-1111": 9} # stores a dictionary inside shorts
key_fn = lambda pair: (-pair[1], pair[0]) # creates a sorting method using lambda and sorting based on the value from largest to smallest then the keys A-Z for tiebreakers
print(key_fn(("SKU-1042", 13))) # prints the tuple with lambda so the value prints before the key
# W5: (13, 'SKU-1042')
ranked = sorted(shorts.items(), key=key_fn) # creates a sorted list based on the key_fn on shorts key and value pairs then sotres it in ranked
print(ranked) # prints the list stored in ranked
# W6: [('SKU-0420', 9), ('SKU-1111', 9), ('SKU-5866', 4)]
print(type(ranked).__name__) # prints the type which is a list then .__name__ makes it a string
# W7: list
print(sorted(shorts)) # prints a sorted list of keys in A-Z order
# W8: ['SKU-0420', 'SKU-1111', 'SKU-5866']

def format_short(sku, qty): # creates a function called format_short with two parameters called sku and qty
    return f"SHORT {sku}: {qty}" # returns an f string with sku and qty

line = format_short("SKU-0420", 9) # stores the return of the format_short with the sku and qty in line
# W9: Nothing
print(line) # prints the return from the format_short function
# W10: SHORT SKU-0420: 9

m = re.search(r"PO-(\d{4})", "bad line: PO-0812,SKU-1042") # uses a regex pattern to search through the string for a match then stores the result in m
print(m.group(0)) # prints the entire match as a string
# W11: PO-0812
print(m.groups()) # prints a tuple of the capture groups
# W12: [('0812',)]

conn = sqlite3.connect(":memory:") # opens a database only using RAM
cur = conn.cursor() # creates a cursor on the connection
cur.execute("CREATE TABLE bins (sku TEXT, qty INTEGER)") # creates a table called bins with the following columns and formats: sku TEXT, qty INTEGER
cur.executemany("INSERT INTO bins VALUES (?, ?)", [("SKU-0420", 9), ("SKU-5866", 4), ("SKU-1111", 9)]) # inserts the tuples as values into the table with the following format: (?, ?)
print(cur.execute("SELECT COUNT(*) FROM bins").fetchone()) # fetches a count of all the rows as a 1-item tuple
# W13: (3,)
print(cur.execute("SELECT sku FROM bins WHERE qty = ? ORDER BY sku ASC", (9,)).fetchall()) # creates a list of 1-item tuples for each sku where the qty is equal to 9 and order the tuples based on smallest to largest sku
# W14: [('SKU-0420',), ('SKU-1111',)]
print(cur.execute("SELECT sku FROM bins WHERE qty = ?", (99,)).fetchall()) # creates a list of 1-item tuples of the sku for the rows where the qty is equal to 99
# W15: []
conn.close() # closes the connection

# CORRECTIONS
# W4: Namespace - args is a Namespace, not a list
# W5: (-13, 'SKU-1042') - missing the - 
# W12: ('0812',) - .groups returns a tuple of the capture groups