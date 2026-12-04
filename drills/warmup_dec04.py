# Run: python drills/warmup_dec04.py
# Friday Dec 4 warm-up. Write your prediction after every label (W1, W2, ...) BEFORE running the file.

import re # loads the re module
import sqlite3 # loads the SQL module

conn = sqlite3.connect(":memory:") # opens a database only using RAM
cur = conn.cursor() # the cursor sends SQL and holds the result
cur.execute("CREATE TABLE receipts (po TEXT, sku TEXT, received INTEGER)") # creates a table called receipts and has the following columns and formats: po TEXT, sku TEXT, received INTEGER
cur.executemany( # inserts the tuples into receipts table with the following format: (?, ?, ?)
    "INSERT INTO receipts VALUES (?, ?, ?)",
    [("PO-55020", "SKU-3301", 8), ("PO-55020", "SKU-0442", 5), ("PO-55021", "SKU-3301", 2)],
)

rows = cur.execute("SELECT sku FROM receipts WHERE po = ? ORDER BY sku", ("PO-55020",)).fetchall() # selects the sku's from receipts table where the po is equal to "PO-55020" then ordered in alphabetical order of sku, each one is put into a tuple inside a list
print(rows) # prints the list of results which is tuples
# W1: [('SKU-0442',), ('SKU-3301',)]
print(rows[0]) # prints the first tuple in the list
# W2: ('SKU-0442')
print(rows[0][0]) # prints just the first item of the first tuple in the list
# W3:'SKU-0442'
one = cur.execute("SELECT received FROM receipts WHERE sku = ? ORDER BY received DESC", ("SKU-3301",)).fetchone() # selects received from receipts table where the sku is equal to "SKU-3301" and has the highest numerical order based on received. The first tuple is the result
print(one) # prints the tuple that matches while also having the highest numerical received value
# W4: (8,)
total = cur.execute("SELECT SUM(received) FROM receipts WHERE sku = ?", ("SKU-3301",)).fetchone()[0] # stores the first item only of a 1-item tuple that holds the sum of all received for the rows where sku is equal to "SKU-3301"
print(total + 1) # prints the total plus 1
# W5: 11
none_row = cur.execute("SELECT sku FROM receipts WHERE po = ?", ("PO-99999",)).fetchone() # selects the sku from receipts where the po is equal to "PO-99999", whatever comes first in the original order is the result for the tuple
print(none_row) # returns None because there are no rows that match
# W6: None
print(cur.execute("SELECT sku FROM receipts WHERE po = ?", ("PO-99999",)).fetchall())# creates a list 1-item tuples holding the skus where the po is equal to "PO-99999", with no matches the list will be empty
# W7: []

m = re.fullmatch(r"(PO-\d{5}),(SKU-\d{4})", "PO-55021,SKU-3301") # creates a regex pattern to fullmatch the string with two capture groups 
print(m.groups()) # prints a tuple with each item being a capture group
# W8: ('PO-55021', 'SKU-3301')
m2 = re.fullmatch(r"SKU-(\d{4})", "SKU-0442") # creates a regex pattern then looks for a fullmatch in the string then assigns the result to m2
print(m2.groups()) # prints the capture groups in m2 as a tuple
# W9: ('0442',)
print(m2.group(1) + "0") # prints the first capture group string with "0" concatenated onto the end
# W10: '04420'
print(int(m2.group(1)) + 1) # prints the first capture group as an integer with 1 added onto it
# W11: 443


def flag_short(ordered, received): # creates a function called flag_short with two parameters called ordered and received
    print("checking") # prints the string "checking"
    return ordered - received # returns ordered minus received


x = flag_short(10, 7) # runs the flag_short function with 10 and 7, then prints checking and stores ordered minus received inside x
# W12: checking
print(x, [x]) # prints the value stored in x then again with that value in brackets
# W13: 3 [3]

# CORRECTIONS:
# W2: ('SKU-0442',) - this is a tuple so it must have the comma
# W3: SKU-0442 - prints a string so there is no quotes
# W10: 04420 - prints a string so there is no quotes
