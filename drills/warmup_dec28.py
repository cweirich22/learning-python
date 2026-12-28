# Run: python drills/warmup_dec28.py data/receipts.txt --min-short 4
import argparse # loads the argparse module
import re # loads the re module
import sqlite3 # loads the built-in python SQLite module
import subprocess # loads the subprocess module
import sys # loads the sys module

parser = argparse.ArgumentParser() # creates an argument parser and assings it to parser
parser.add_argument("path") # adds the path argument to the parser
parser.add_argument("--min-short", type=int, default=1) # creates the --min-short argument which is an integer and default value set to 1 then adds it to parser
args = parser.parse_args(sys.argv[1:]) # parses the arguments after the script and stores them inside args

print(args.min_short * 2) # prints the min_short value multiplied by 2
# W1: 8
print(type(args.min_short).__name__) # prints the type min_short is which is an integer 
# W2: integer

lines = ["SKU=SKU-1042 SHORT=6", "SKU= SHORT=3", "SKU=SKU-2210 SHORT=x", "SKU=SKU-1042 SHORT=2"] # stores a list of strings inside lines
totals = {} # creates a empty dictionary called totals
bad = [] # creates an empty list called bad
for line_num, raw in enumerate(lines, start=1): # loops thourhg each line using enumerate with a starting count of 1 and assigns line_num and raw 
    m = re.match(r"^SKU=(\S+) SHORT=(\d+)$", raw) # uses a regex pattern to look for a match in raw then stores the result in m
    if not m: # if m is None
        bad.append((line_num, raw)) # appends the line_num and raw tuple to the bad list
        continue # continues to the next line in lines
    sku, qty = m.groups() # if m has a match the assign asku and qty to the capture groups in m
    totals[sku] = totals.get(sku, 0) + int(qty) # adds the sku if it doesnt exist then adds the qty integer as the value to the totals dictionary
print(totals) # prints the totals dictionary
# W3: {'SKU-1042': 8}
print(bad) # prints the bad list
# W4: [(2, 'SKU= SHORT=3'), (3, 'SKU=SKU-2210 SHORT=x')]

b = re.match(r"^BIN=(\w-\d+)$", "BIN=A-07") # uses a regex pattern to look for a match in the string then stores the result in b
print(b.groups()) # prints a tuple of the capture groups in b
# W5: ('A-07',)

def count_bad(rows): # creates a function called count_bad with a parameter called rows
    print(len(rows)) # prints the length of rows

n = count_bad(bad) # runs count_bad on the bad list and prints the length of rows while storing None inside n
# W6: 2
print(n) # prints None
# W7: Nothing

conn = sqlite3.connect(":memory:") # opens a database only using RAM
cur = conn.cursor() # creates a cursor from the connection
cur.execute("CREATE TABLE receipts (po TEXT, sku TEXT, qty INTEGER)") # creates a table called receipts with the following columns and formats: po TEXT, sku TEXT, qty INTEGER
cur.executemany("INSERT INTO receipts VALUES (?, ?, ?)", [("PO-100", "SKU-1042", 10), ("PO-101", "SKU-1042", 4), ("PO-102", "SKU-2210", 7)]) # inserts the tuples as values in the receipts table using the following format: (?, ?, ?)
cur.execute("SELECT sku, COUNT(*) FROM receipts GROUP BY sku ORDER BY sku DESC") # selects the sku and the count of that sku then groups it by sku and orders it all be sku from largest to smallest
print(cur.fetchall()) # fetchss a list of the tuples
# W8: [('SKU-2210', 1), ('SKU-1042', 2)]
cur.execute("SELECT SUM(qty) FROM receipts WHERE sku = ?", ("SKU-1042",)) # selects the total qty from all skus that match SKU-1042
print(cur.fetchone()) # fetches a single 1-item tuple
# W9: (14,)
cur.execute("SELECT po FROM receipts WHERE sku = ?", ("SKU-9999",)) # selects the po where the sku is equal to SKU-9999
print(cur.fetchone()) # fetches a 1-item tuple but there is no match so the output is None
# W10: None

def check_qty(qty): # creates a function called check_qty with a parameter called qty
    if qty < 0: # checks if the qty is less than 0
        raise ValueError(f"negative qty: {qty}") # if True then raise ValueError with the f string message
    return qty # if False, return the qty

try: # try to run check_qty with -3 and print "ok" if not ValueError is raised, if raised then print caught e
    check_qty(-3) # runs the check_qty function with -3
    print("ok") # prints the string
except ValueError as e: # exception is ValueError is raised and assigns it to e
    print("caught", e) # prints the string with the ValueError
# W11: caught negative qty: -3

def main(argv): # creates a funciton called main with a parameter called argv
    if not argv: # if argv is None
        return 2 # returns 2
    if argv[0] == "missing.txt": # if argv isn't empty then check if argv[0] is equal to the string
        return 1 # if True then return 1
    return 0 # if both are False then return 0

print(main(["missing.txt"])) # prints the return of main with the argv passed in
# W12: 1
print(main([])) # prints the return of main with no argv passed in
# W13: 2

# W14 (explain in your own words): In the for loop above, if the `continue` line were deleted, what exactly would happen when the loop reaches "SKU= SHORT=3"? Name the line that breaks and why.
# the code would end there and not run through the rest of the loop. this can cutoff the rest of the data from being looped through

try: # try running subprocess raising SystemExit(3) which raises a CalledProcessError from the check=True which moves to the exception as e and prints the string with e.returncode
    subprocess.run([sys.executable, "-c", "raise SystemExit(3)"], check=True) # runs the subprocess with raise SystemExit(3) which raises CalledProcessError from the check=True
    print("finished") # prints the string
except subprocess.CalledProcessError as e: # exception for CalledProcessError as e
    print("failed with", e.returncode) # prints the string with the return code of e
# W15: failed with 3


# CORRECTIONS:
# W2: int - not integer
# W7: None - not Nothing
# W14: re.match returns None when there is no match which will raise an AttributeError: 'NoneType' object has no attribute 'groups'

# SCORE: 12/15