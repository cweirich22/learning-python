# Run: python drills/warmup_dec22.py data/po_lines.txt --min-qty 8
import argparse # loads the argparse module
import re # loads the re module
import sqlite3 # loads the built-in python module
import subprocess # loads the subprocess module
import sys # loads the sys module

parser = argparse.ArgumentParser() # creates a argument parser which is assigned to parser
parser.add_argument("path") # adds an argument called "path"
parser.add_argument("--min-qty", type=int, default=1) # adds an argument called min-qty which is an integer and has a default value of 1
args = parser.parse_args(sys.argv[1:]) # assigns the arguemnts after the script to args

print(args) # prints the Namespace of the arguments stored inside args
# W1: Namespace(path='data/po_lines.txt', min_qty=8)
print(type(args).__name__) # prints the type as a plain string
# W2: Namespace
print(args.min_qty) # prints the min_qty integer stored on args
# W3: Namespace(min_qty=8)

args_default = parser.parse_args(["data/po_lines.txt"]) # parses the file path then stores it inside args_default
print(args_default) # prints the Namespace of the path and min_qty default
# W4: Namespace(path='data/po_lines.txt', min_qty=1)

m = re.search(r"SKU-(\d+)", "BIN A-04 SKU-0812 QTY=9") # uses a regex pattern to search for a match in the string then stores the result in m
print(m.groups()) # prints a tuple of the capture groups
# W5: ('0812',)

shorts = {"SKU-2001": 4, "SKU-1042": 9, "SKU-0420": 9} # stores a dictionary inside shorts
ranked = sorted(shorts.items(), key=lambda pair: (-pair[1], pair[0])) # creates a sorted list of shorts key and value pairs with the sorting being values with opposite signs from smallest to largest then keys as the tiebreaker A-Z then storing the list inside ranked
print(ranked) # prints the sorted list stored inside ranked
# W6: [('SKU-0420', 9), ('SKU-1042', 9), ('SKU-2001', 4)]

conn = sqlite3.connect(":memory:") # opens a database only using RAM
cur = conn.cursor() # creates a cursor for the connection
cur.execute("CREATE TABLE skus (sku TEXT, qty INTEGER)") # creates a table called skus with the following columns and formats: sku TEXT, qty INTEGER
cur.executemany("INSERT INTO skus VALUES (?, ?)", [("SKU-1042", 12), ("SKU-2001", 5)]) # inserts the tuples as values into the skus table with the following format: (?, ?)
cur.execute("SELECT sku FROM skus WHERE sku = ?", ("SKU-9999",)) # selects the skus that are equal to SKU-9999 which is None.
print(cur.fetchall()) # fetches an empty list since theres no matching skus
# W7: []
cur.execute("SELECT COUNT(*) FROM skus") # selects the count of all the skus
print(cur.fetchone()) # puts the count into a 1-item tuple
# W8: (2,)
cur.execute("SELECT sku, qty FROM skus ORDER BY qty DESC") # selects the sku and qty and orders them based on qty largest to smallest
print(cur.fetchall()) # creates a list of tuples with the correct order
# W9: [('SKU-1042', 12), ('SKU-2001', 5)]
conn.close() # closes the connection

def format_short(sku, qty): # creates a function called format_short with two parameters called sku and qty
    return f"SHORT {sku}: {qty}" # returns the f string with sku and qty

format_short("SKU-1042", 9) # calls the format_short function with SKU-1042 and 9
print("after format_short") # prints the string
# W10: after format_short

try: # try running the subprocess which has sys.exit(2) and if it raises a CalledProcessError then assign it to e and print the e.returncode in a string
    subprocess.run([sys.executable, "-c", "import sys; sys.exit(2)"], check=True) # runs a python script with subprocess which has sys.exit(2) and check=True raises the CalledProcessError (on non-zero exit code)
    print("child ok") # this string never prints
except subprocess.CalledProcessError as e: # goes here once CalledProcessError is raised and assigns it to e
    print("caught:", e.returncode) # prints a string with e.returncode
# W11: caught: 2

# W12 (Yesterday's B1(a) miss — answer in 1 sentence):
# When main([]) runs with no arguments, what does argparse print, to which stream (.out or .err), and what exception/exit code does it raise?
# W12: argparse prints error message to stderr and it raises SystemExit(2)

# W13 (Yesterday's B1(b) miss — answer in 2 sentences):
# For a missing file (python -m po_recon.cli missing.txt), trace every step from parse_args to PowerShell seeing exit code 1, naming the exact line inside `if __name__ == "__main__":`.
# W13: argparse succeeds and if not path.exists() returns 1. then raise SystemExit(main()) turns the return into exit code 1

# CORRECTIONS: 
# W3: 8 - prints only the value min_qty is

# SCORE: 12/13
