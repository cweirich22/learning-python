# Run: python drills/warmup_dec11.py
import re # loads the re module
import sqlite3 # loads python built-in sqlite3 module

on_hand = {"D-14": 8, "A-05": 0, "C-20": 25} # stores a dictionary to on_hand
print(sorted(on_hand.items())) # prints a list of the on_hand dictionary with both the keys and values, sorted by key alphabetically
# W1: [('A-05', 0), ('C-20', 25), ('D-14', 8)]
print(sorted(on_hand)) # prints a list of alphabetically sorted on_hand keys
# W2: ['A-05', 'C-20', 'D-14']
for bin_code, qty in sorted(on_hand.items()): # ach (key, value) pair is unpacked into bin_code and qty, in key order A–Z
    if qty > 0: # checks if the qty is greater than 0
        print(bin_code, qty) # if true then print the bin_code and qty
# W3 (every line this loop prints):
# C-20 25
# D-14 8

shorts = {"SKU-2210": 5, "SKU-1042": 13, "SKU-0990": 5} # stores a dictionary inside shorts
ranked = sorted(shorts.items(), key=lambda pair: (-pair[1], pair[0])) # creates a list of the sorted shorts dictionary, sorting based on the values from largest to smallest then the key as tiebreaker
print(ranked) # prints the sorted list
# W4: [('SKU-1042', 13), ('SKU-0990', 5), ('SKU-2210', 5)]
print(ranked[0][0]) # prints the key of the first item in the ranked list
# W5: SKU-1042

m = re.search(r"PO-(\d{5})", "late PO-10044 at dock 4") # uses a regex pattern to search for a match in the string then stores the result in m
print(m.groups()) # prints a tuple of the capture groups, theres only one
# W6: ('10044',)
print(m.group(1)) # prints the first capture group as plain text
# W7: 10044

conn = sqlite3.connect(":memory:") # opens a database only using RAM
cur = conn.cursor() # creates a cursor that sends the SQL and stores the results
cur.execute("CREATE TABLE receipts (sku TEXT, qty INTEGER)") # creates a table called receipts with the following columns and format: sku TEXT, qty INTEGER
cur.executemany("INSERT INTO receipts VALUES (?, ?)", [("SKU-1042", 40), ("SKU-2210", 15), ("SKU-1042", 7)]) # inserts all the tuples as values with the (?, ?) format
print(cur.execute("SELECT COUNT(*) FROM receipts WHERE sku = ?", ("SKU-1042",)).fetchone()) # fetches and prints a tuple of just the count of all the rows where the sku is equal to SKU-1042
# W8: (2,)
print(cur.execute("SELECT SUM(qty) FROM receipts WHERE sku = ?", ("SKU-1042",)).fetchone()[0]) # fetches and prints the first item of a tuple which is the sum of all qty where the sku is equal to SKU-1042
# W9: 47
print(cur.execute("SELECT sku FROM receipts WHERE qty > 100").fetchall()) # fetches all the sku where the qty is greater than 100 and puts each match into a tuple inside a list. no matches results in an empty list
# W10: []
conn.close() # closes the connection

def short_qty(ordered, received): # creates a function called short_qty with two parameters called ordered and received
    print(ordered - received) # prints ordered minus received

z = short_qty(20, 15) # runs the short_qty function and prints 20 minus 15 but with no return None is stored in z
# W11: 5
print(z) # prints what's stored in z which is None since there was no return in the short_qty function
# W12: None

w = print("SKU-3300") # prints the string but doesnt store the result in w
# W13: SKU-3300
print(w) # prints None as nothing was stored inside w
# W14: None

# QUESTIONS:
# B1: `capsys.readouterr()` gives back an object with `.out` and `.err`. Which one holds text from `print()`? Which one holds argparse's usage error? 
#     Which one do your `test_cli.py` tests assert on, and why?
# ANSWER: .out holds the print and .err holds the argparse error. the tests assert on .out 
# B2: What does `parser.parse_args()` read when `main()` is called with no argument, and what does it read when a test calls `main(["data/po_lines.txt"])`? 
#     Why do tests pass a list?
# ANSWER:parser.parseargs will read the command line for the argument since main has argv=None. when an argument is passed into main then the parser uses that argument
# B3: Running the CLI with no arguments ends with exit code 2, but `main()` never says `return 2`. Where does the 2 come from? And where does the 1 for a 
#     missing file come from, and how does it get to the shell?
# ANSWER: we don't use return but instead we system exit with exit code 2. a 1 comes from the return which when using systemexit it gets to the shell
# B4: Who reads `pythonpath = ["src"]` in `pyproject.toml`? What do you have to do in PowerShell before `python -m po_recon.cli data/po_lines.txt` works, and why?
# ANSWER: pytest reads the python path in the pyproject.toml. in the powershell you need to assign the pythonpath to the environment or else it will not be able to look in the src folder
# B5: Explain `key=lambda pair: (-pair[1], pair[0])` piece by piece. What is `pair`? Why the minus sign? What job does `pair[0]` do?
# ANSWER: key=lambda means it will sort using lambda with the second item from largest to smallest then the first item being the tiebreaker. the minus puts in reverse order from largest to smallest and pair[0] is the index to call on the first item