# Run: python drills/quiz_dec26_partA.py data/cycle_counts.txt --min-count 2
import argparse # loads the argparse module
import re # loads the re module
import sqlite3 # loads the built-in python SQLite module
import sys # loads the sys module
from pathlib import Path # loads Path from the pathlib module

parser = argparse.ArgumentParser() # creates an argument parser and assigns it to parser
parser.add_argument("path") # creates an argument called path
parser.add_argument("--min-count", type=int, default=1) # creates an argument called --min-count which is an integer with a default value of 1
args = parser.parse_args(sys.argv[1:]) # parses the arguments after the script and puts them as Namespace in args

print(args) # prints the Namespace of args
# A1: Namespace(path='data/cycle_counts.txt', min_count=2)
print(Path(args.path).name) # prints the args.path as a path and .name makes it a string without the quotes
# A2: data/cycle_counts.txt

counts = {"B-02": 3, "A-10": 3, "C-01": 9, "A-03": 0} # stores a dictionary inside counts
print(sorted(counts)) # creates a sorted list of keys from the counts dictionary
# A3: ['A-03', 'A-10', 'B-02', 'C-01']
print(sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:2]) # creates a sorted list of tuples using items() with the sorting done by pair[1] negating sign from largest to smallest and pair[0] as tiebreaker A-Z then only puts the first two tuples in the list
# A4: [('C-01', 9), ('A-10', 3), ('B-02', 3)]

kept = [] # stores an empty list inside kept
for bin_id, qty in sorted(counts.items()): # loops through the bin_id and qty in the sorted counts list of tuples
    if qty < args.min_count: # checks if the qty is less than the args.min_count which means less than 2
        continue # if True then continue to the next item in the loop
    kept.append(bin_id) # append the bin_id to the kept list
print(kept) # prints the kept list
# A5: ['A-03']

for num, text in enumerate(["BIN=A-01 QTY=4", "", "BIN=A-02 QTY=?"], start=1): # loops through the num and text using enumerate on the list of strings with the counting starting at 1
    if not text.strip(): # checks if the text is empty after stripping the text
        continue # if empty then continue to the next item in the loop
    print(num, text.split()[1]) # prints the number along with the second index of the split text which is QTY=4
# A6: 1 

m = re.match(r"^BIN=(\w-\d+) QTY=(\d+)$", "BIN=A-01 QTY=4") # uses a regex pattern to look for a match in the string
print(m.groups()) # prints the capture groups as a tuple which is stored inside m
# A7: ('A-01', '4')
print(re.match(r"^BIN=(\w-\d+) QTY=(\d+)$", "BIN=A-02 QTY=?")) # uses a regex pattern to look for a match in the string then prints the result
# A8: forgot the format for this answer

try: # try converting the string into an integer which will raise a ValueError so it moves on to printing bad qty
    int("?") # tries converting ? to an integer
    print("converted") # skips thsi prints because ValueError was raised
except ValueError: # ValueError exception is raised 
    print("bad qty") # prints bad qty
# A9: bad qty

def total(rows): # creates a function called total with a parameter calles rows
    return sum(rows) # returns the sum of rows

def show(rows): # creates a function called show with a parmeter called rows
    print(sum(rows)) # prints the sum of rows

x = total([2, 3]) # stores the return in x which is 5
# A10: Nothing
y = show([2, 3]) # prints 5 but stores None in y
# A11: 5
print(x, y) # prints 5 and None
# A12: 5 None

conn = sqlite3.connect(":memory:") # opens a database only using RAM
cur = conn.cursor() # creates a cursor with the connection
cur.execute("CREATE TABLE counts (bin_id TEXT, sku TEXT, qty INTEGER)") # creates a table called counts with the following columns and formats: bin_id TEXT, sku TEXT, qty INTEGER
cur.executemany("INSERT INTO counts VALUES (?, ?, ?)", [("A-01", "SKU-1042", 4), ("A-02", "SKU-1042", 6), ("B-01", "SKU-2210", 1)]) # inserts the tuples as values with the following formats: (?, ?, ?)
cur.execute("SELECT sku, SUM(qty) FROM counts WHERE qty >= ? GROUP BY sku ORDER BY sku", (args.min_count,)) # selects the sku and sum of qtys for rows where qty is greater than or equal to 2 with groups based on sku and ordering by sku A-Z
print(cur.fetchall()) # prints a list of 2-item tuples
# A13: [('SKU-1042', 10)]
cur.execute("SELECT COUNT(*) FROM counts WHERE sku = ?", ("SKU-2210",)) # selects the count of rows that match the sku "SKU-2210"
print(cur.fetchone()[0]) # prints only the first item of the tuple
# A14: 1


# CORRECTIONS:
# A2: cycle_counts.txt - removes that path when using .name
# A4: [('C-01', 9), ('A-10', 3)] - only shows the first two items in the list
# A5: ['A-10', 'B-02', 'C-01'] - all of these have a qty higher than the min_qty
# A6: 1 QTY=4 
# A6: 3 QTY=?
# A8: None - there is no match because the second capture group needs digits

# SCORE: 8/14
