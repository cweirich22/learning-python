# Run: python drills/warmup_dec15.py A-05 12
import sys # loads the sys module
import re # loads the re module
import sqlite3 # loads the built-in python SQLite module

counts = {"SKU-4410": 3, "SKU-0105": 11, "SKU-2002": 3} # stores a dictionary inside counts
print(sorted(counts)) # prints a sorted A-Z list of the keys in counts
# W1: ['SKU-0105', 'SKU-2002', 'SKU-4410']
print(sorted(counts.items())[0]) # prints the first tuple in the sorted counts list
# W2: ('SKU-0105', 11)
print(sorted(counts.values())) # prints a sorted list of the values in counts
# W3: [3, 3, 11]
top = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0])) # creates a sorted list of tuples ordered by the largest to smallest qty with the sku A-Z tiebreaker
print(top[-1]) # prints the last tuple in the sorted list
# W4: ('SKU-4410', 3)

print(sys.argv[1]) # prints the first argument after the script
# W5: A-05
print(int(sys.argv[2]) * 2) # converts the second argument into an integer then multiplies it by 2, prints the result
# W6: 24
print(len(sys.argv)) # prints the length of sys.argv which is three including the script and two arguments
# W7: 3 

m = re.search(r"LOT-(\d{3})", "recv LOT-207 dock 4") # uses a regex to search for a match in the string then stores the result inside m
print(m.groups()) # prints a tuple of the capture groups which theres only one
# W8: ('207',)

conn = sqlite3.connect(":memory:") # opens a database only using RAM
cur = conn.cursor() # creates a cursor object from the connection, which is used to run SQL and fetch rows
cur.execute("CREATE TABLE counts (bin TEXT, qty INTEGER)") # creates a table called counts which has the following columns and formats: bin TEXT, qty INTEGER
cur.executemany("INSERT INTO counts VALUES (?, ?)", [("A-05", 12), ("B-01", 0), ("A-05", 4)]) # inserts values into the counts table with the format: (?, ?). the input values is the list of tuples
print(cur.execute("SELECT SUM(qty) FROM counts WHERE bin = ?", ("A-05",)).fetchone()[0]) # fetches a sum of qty for the rows where the bin is equal to A-05 then prints just the first item of the tuple
# W9: 16
print(cur.execute("SELECT bin FROM counts WHERE qty > ?", (100,)).fetchone()) # fetches the bin where qty is greater than 100 which has no matches. this prints None
# W10: None
print(cur.execute("SELECT bin FROM counts ORDER BY qty").fetchall()) # fetches all the bins from counts, ordered by qty smallest to largest
# W11: ('B-01', 'A-05', 'A-05')
conn.close() # closes the connection

def check_qty(qty): # creates a function called check_qty with a parameter called qty
    if qty < 0: # checks if qty is less than 0
        return 3 # if true then return 3
    return 0 # if false then return 0

print(check_qty(-2)) # prints the result of running check_qty function with -2
# W12: 3
check_qty(5) # theres no print so nothing prints here
# W13:

def load(path): # creates a function called load with a parameter called path
    raise FileNotFoundError(path) # raises FileNotFoundError with the message as path

try: # try to run load function on the path which raises FileNotFoundError so this moves to the except which assigns err as the FileNotFoundError then prints a string with err
    load("data/missing.txt") # runs the path through the load function
except FileNotFoundError as err: # once FileNotFoundError is raised run the indented code, FileNotFoundError is named err
    print("ERROR:", err) # prints the two arguments with a space between
# W14: ERROR: data/missing.txt

# CORRECTIONS:
# W11: [('B-01',), ('A-05',), ('A-05',)] - fetchall() puts the find into a list with 1-item tuples as the items
# 13: Nothing - make sure to write nothing next time