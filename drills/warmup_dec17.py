# Run: python drills/warmup_dec17.py data/po_lines.txt SKU-5866
import sys # loads the sys module
import re # loads the re module
import sqlite3 # loads the built-in python SQLite module
import argparse # loads the argparse module

print(sys.argv[2]) # prints the second argument after the script
# W1: SKU-5866
print(len(sys.argv)) # prints the length of the script and the two arguments
# W2: 3

parser = argparse.ArgumentParser() # creates an argument parser and assigns it to parser
parser.add_argument("path") # adds the path argument to parser
args = parser.parse_args(["data/receipts.txt"]) # parses the path to the path argument then stores it inside args
print(args) # prints the NameSpace which is the path
# W3: NameSpace
print(args.path) # prints the path stored in args
# W4: data/receipts.txt

shorts = {"SKU-5866": 8, "SKU-1111": 2, "SKU-0420": 8} # stores a dictionary inside shorts
ranked = sorted(shorts.items(), key=lambda pair: (-pair[1], pair[0])) # creates a sorted list of the items in the shorts dictionary with the sorting method being values largest to smallest then tiebreakers being keys A-Z
print(ranked) # prints the sorted list of tuples
# W5: [('SKU-0420', 8), ('SKU-5866', 8), ('SKU-1111', 2)]
print(ranked[0][1]) # prints the second item in the first tuple in the ranked sorted list
# W6: 8
print(type(ranked).__name__) # prints the type ranked is but just the name as a string, excluded the brackets and class
# W7:
for sku, qty in ranked: # loops through the sku and qty in ranked
    print(f"SHORT {sku}: {qty}") # prints f string with the sku and qty
# W8: 
# SHORT SKU-0420: 8
# SHORT SKU-5866: 8
# SHORT SKU-1111: 2

empty = [] # stores an empty list in empty
for sku, qty in empty: # loops through the sku and qty in empty
    print(f"SHORT {sku}: {qty}") # prints f string with sku and qty. since empty list is empty there will be nothing printed
print("done") # prints the string
# W9: done

def short_line(sku, qty): # creates a function called short_line with two parameters called sku and qty
    return f"SHORT {sku}: {qty}" # returns the f string with sku and qty

result = short_line("SKU-1111", 2) # stores the return of calling short_line with the sku and qty
# W10: Blank - nothing prints
print(result) # prints the return that was stored in result
# W11: SHORT SKU-1111: 2

m = re.search(r"SKU-(\d{4})", "line 5: PO-000,SKU-1042,ORDERED=50") # uses a regex pattern to search for a match in the string, then stores the result in m
print(m.group(0)) # prints the entire match in m
# W12: SKU-1042
print(m.groups()) # prints a tuple of all the capture groups
# W13: ('1042',)

conn = sqlite3.connect(":memory:") # opens a database only using RAM
cur = conn.cursor() # creates a cursor, the object used to run SQL on the connection
cur.execute("CREATE TABLE shorts (sku TEXT, qty INTEGER)") # creates a table called shorts with the following columns and formats: sku TEXT, qty INTEGER
cur.executemany("INSERT INTO shorts VALUES (?, ?)", ranked) # inserts the items in the ranked tuples as values in the following format: (?, ?)
print(cur.execute("SELECT SUM(qty) FROM shorts").fetchone()) # fetches a single tuple of the total qty in the shorts table
# W14: (18,)
print(cur.execute("SELECT sku FROM shorts WHERE qty = ? ORDER BY sku DESC", (8,)).fetchall()) # creates a list of tuples for each sku where the qty is equal to 8 ordered by SKU from largest to smallest
# W15: [('SKU-5866',), ('SKU-0420',)]
conn.close() # ends the connection

# CORRECTIONS:
# W3: NameSpace(path='data/receipts.txt') - NameSpace is correct but needs to have the path included. 
# W7: list - ranked is a list which became a list because sorted()