# Run: python drills/warmup_dec29.py data/putaway.txt --max-qty 6
import argparse # loads the argparse module
import re # loads the re module
import sqlite3 # loads the built-in python module
import subprocess # loads the subprocess module
import sys # loads the sys module

parser = argparse.ArgumentParser() # creates an argument parser called parser
parser.add_argument("path") # creates an argument for the parser called path
parser.add_argument("--max-qty", type=int, default=10) # creates an argument for parser called --max-qty which is an integer and has a default value of 10
args = parser.parse_args(sys.argv[1:]) # Namespace for the arguments

print(args) # prints the Namespace stored in args
# W1: Namespace(path='data/putaway.txt', max_qty=6)
print(type(args.max_qty).__name__) # prints the type of max_qty
# W2: int
print(type(args.path).__name__) # prints the type of the path
# W3: str

for num, dock in enumerate(["DOCK-01", "DOCK-02"], start=1): # loops through the num and dock using enumerate starting at 1 for num and dock as the string in the list
    print(num, dock) # prints the two values with a space
# W4:
# (1, 'DOCK-01')
# (2, 'DOCK-02')

m = re.search(r"BIN-(\d+)", "PUTAWAY SKU-1042 BIN-07 QTY=3") # uses a regex pattern to search for a match in the string then stores the result in m
print(m.group(0)) # prints the entire match
# W5: BIN-07
print(m.groups()) # prints the capture groups as a tuple
# W6: ('07',)

def log_putaway(sku): # creates a function called log_putaway with a parameter called sku
    print("put away", sku) # prints the string with sku

result = log_putaway("SKU-1042") # prints the string with sku and stores None in result
# W7: put away SKU-1042
print(result) # prints None which is stored isnide result
# W8: None

def count_lines(lines): # creates a function called count_lines with a parameter called lines
    return len(lines) # returns the length of lines

n = count_lines(["A", "B", "C"]) # stores the length of lines in n which is 3
# W9: Nothing
print(n) # prints the length of lines which is stroed inside n
# W10: 3

conn = sqlite3.connect(":memory:") # opens a database only using RAM
cur = conn.cursor() # creates the cursor with the connection
cur.execute("CREATE TABLE putaway (bin_id TEXT, qty INTEGER)") # creates a table called putaway with the following columns and formats: bin_id TEXT, qty INTEGER
cur.executemany("INSERT INTO putaway VALUES (?, ?)", [("B-07", 3), ("A-02", 8), ("A-01", 8)]) # inserts the tuples as values into the putaway table with the following format: (?, ?)
cur.execute("SELECT bin_id FROM putaway WHERE qty <= ? ORDER BY qty DESC, bin_id", (args.max_qty,)) # selects the bin_id for the rows where the qty is less than or equal to 6 with the order being largest qty to smallest and bin_id being the tiebreaker A-Z
print(cur.fetchall()) # creates a list of 1-item tuples
# W11: [('B-07',)]
cur.execute("SELECT SUM(qty) FROM putaway WHERE bin_id = ?", ("Z-99",)) # selects the sum of qty for the rows where the bin_id is equal to "Z-99" which is None
print(cur.fetchone()) # fetches the match which is None and puts it in a 1-item tuple
# W12: None
conn.close() # closes the connection

try: # try running raise SystemExit(1) using subprocess which check=True raises CalledProcessError so the string with the e.returncode is printed
    subprocess.run([sys.executable, "-c", "raise SystemExit(1)"], check=True) # the child process exits with code 1, and check=True turns that into CalledProcessError
    print("putaway ok") # this is skipped
except subprocess.CalledProcessError as e: # exception for CalledProcessError which is assigned as e
    print("putaway failed, exit", e.returncode) # prints the string with the e.returncode
# W13: putaway failed, exit 1

# W14 (explain in 1–2 sentences, and name the EXACT line that breaks and the error type):
# In this loop, what happens on "BIN= QTY=4" if the `continue` under `if m is None:` is deleted?
#   for raw in ["BIN=A-01 QTY=4", "BIN= QTY=4"]:
#       m = re.match(r"^BIN=(\w-\d+) QTY=(\d+)$", raw)
#       if m is None:
#           print("bad:", raw)
#           continue
#       bin_id, qty = m.groups()
# W14: the line that breaks is the for line since this stops the loop at the first instance while there is 2 items in the list that need to be looped through

# W15 (explain in 1–2 sentences): What does check=True change about subprocess.run, and what would W13 print if check=True were removed?
# W15: check=True is what saises the CalledProcessError, it runs the code and needs the exception for the CalledProcessError or else the code will crash


# CORRECTIONS:
# W4: 1 DOCK-01 and 2 DOCK-02 - prints the values separated, not a tuple
# W12: (None,) - SUM() with no matching rows still returns one row with a NULL in it so fetchone() gives (None,)
# W14: the line that fails is m = re.match(r"^BIN=(\w-\d+) QTY=(\d+)$", raw). continue skips the rest of the body for the current line
# W15: half right. check=True is what makes a non-zero exit raise CalledProcessError. Without it, nothing crashes.

# SCORE: 11/15 FAIL