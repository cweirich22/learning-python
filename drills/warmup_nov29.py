# Run: python drills/warmup_nov29.py
import re # loads the re module
import sqlite3 # loads the sqlite3 module
import subprocess # loads the subprocess module
import sys # loads the sys module

m = re.search(r"BIN-(\w\d)", "Pick from BIN-D7 at 09:14") # searches through the string using a pattern with one capture group
print(m.groups()) # prints a tuple of all the groups inside m
# W1: ('D7',)
print(m.group(1)) # prints a single group in m as a string
# W2: D7

dock = "Dock 4" # assigns a string to dock
print(dock) # prints the string
# W3: Dock 4
print([dock]) # prints a new list with the value of dock inside it 
# W4: Error

conn = sqlite3.connect(":memory:") # opens a database only using RAM
conn.execute("CREATE TABLE receipts (po TEXT, qty INTEGER)") # creates a table called receipts with the columns in the following format: po TEXT, qty INTEGER
conn.executemany("INSERT INTO receipts VALUES (?, ?)", [("PO-10001", 40), ("PO-10002", 0), ("PO-10003", 12)]) # inserts all the tuples into receipts with the format (?, ?)
row = conn.execute("SELECT COUNT(*) FROM receipts WHERE qty > 0").fetchone() # fetches the 1-item tuple of the count for the rows where qty > 0
print(row) # prints the 1-item tuple
# W5: ('2',)
print(row[0] + 1) # prints the first item in the tuple with 1 added to it
# W6: Error - can't add an integer to a string

damages = {"crushed": 2, "wet": 6, "torn": 4} # creates a dictionary and assigns it to damages
ranked = sorted(damages.items(), key=lambda pair: -pair[1]) # sorts damages based on the value in each pair with each sign inverted. items() gives each dictionary entry as a 2-item tuple then sorted() put them into a list
print(ranked) # prints ranked which is the sorted dictionary
# W7: {'wet': 6, 'torn': 4, 'crushed': 2}
print(ranked[0][0]) # prints the first pair in the list but only the key
# W8: wet

bins = ["12", "3", "105"] # assigns a list of string to bins
print(sorted(bins)) # prints a sorted bins which is based on alphabetical sorting from smallest to largest
# W9: ['105', '12', '3']
print(sorted(bins, key=int)) # prints bins sorted with the strings being converted to integers then organized based on smallest to largest
# W10: [3, 12, 105]

r = subprocess.run([sys.executable, "-c", "import sys; sys.exit(3)"]) # runs a separate program with the same python as this file then stops with exit code 3
print(r.returncode) # prints the returncode for r
# W11: 3

# CORRECTIONS:
# W4: ['Dock 4'] - creates a new list with dock values inside it
# W5: (2,) - tuple was correct but wrong type as the value in the tuple is an integer
# W6: 3 - adds 1 to the count which will return 3 and using index [0] prints the value by itself rather than the entire tuple
# W7: [('wet', 6), ('torn', 4), ('crushed', 2)] - 
# W10: ['3', '12', '105'] - order is correct but the values are still strings so the quotes stay
