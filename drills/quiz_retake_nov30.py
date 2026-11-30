# Run: python drills/quiz_retake_nov30.py BIN-C4 15
import re # loads the re module
import sqlite3 # loads the SQL module
import subprocess # loads the subprocess module
import sys # loads the sys module

print(sys.argv[1]) # prints the first argument as a string
# R1: BIN-C4
r = subprocess.run([sys.executable, "-c", "import sys; sys.exit(2)"]) # runs a separate program using the same python as this file and stops with exit code 2
print(r.returncode) # prints the return code of r
# R2: 2

m = re.search(r"PO-(\d{5})", "Received PO-48213 at Dock 2") # creates a regex that is searched in the string
print(m.groups()) # prints a 1-item tuple of the capture group
# R3: ('48213',)
print(m.group(1)) # prints the first capture group as a string
# R4: 48213

carrier = "FedEx Freight" # assigns a string to carrier
print(carrier) # prints the string assigned to carrier
# R5: FedEx Freight
print([carrier]) #creates a list which has carrier string as the item
# R6: ['FedEx Freight']

conn = sqlite3.connect(":memory:") # opens a database only using RAM
conn.execute("CREATE TABLE pallets (pallet TEXT, dock TEXT, cases INTEGER)") # creates a table called pallets with the following columns and formats: pallet TEXT, dock TEXT, cases INTEGER
conn.executemany("INSERT INTO pallets VALUES (?, ?, ?)", # inserts the values of the list of tuples into pallets with (?, ?, ?) format
                 [("PL-01", "D1", 30), ("PL-02", "D2", 0), ("PL-03", "D1", 18)]) # these are the tuples being inserted with a tuple for each row
row = conn.execute("SELECT COUNT(*) FROM pallets WHERE dock = ?", ("D1",)).fetchone() # fetches the count of all the rows with "D1"
print(row) # prints the 1-item tuple with count as the first item
# R7: (2,)
print(row[0] * 10) # multiplies the first index of the tuple by 10
# R8: 20
rows = conn.execute("SELECT pallet FROM pallets WHERE cases > 0 ORDER BY pallet").fetchall() # selects only pallets where cases is greater than 0 then sorts them based on smallest pallet to largest
print(rows) # prints a list of 1-item tuples, one tuple per row (one column selected)
# R9: ('PL-01', 'PL-03')
empty = conn.execute("SELECT pallet FROM pallets WHERE cases > 100").fetchone() # no row matches, so fetchone() returns None
print(empty) # prints None (not a tuple at all)
# R10: (,)

shortages = {"SKU-2001": 3, "SKU-2002": 9, "SKU-2003": 1} # assigns a dictionary to shortages
ranked = sorted(shortages.items(), key=lambda pair: -pair[1]) # list of (key, value) tuples, sorted by value from highest to lowest (the minus sign flips the order)
print(ranked) # prints the list of tuples in sorted order
# R11: [('SKU-2002', 9), ('SKU-2001', 3), ('SKU-2003', 1)]
print(sorted(shortages)) # looping over a dict gives only its keys, so this prints a list of the keys sorted alphabetically. Values are ignored.
# R12: [{'SKU-2003': 1, 'SKU-2001': 3, 'SKU-2002': 9}]

aisles = ["20", "4", "110"] # assigns a list to aisles
print(sorted(aisles)) # returns a new list of the same strings, compared as text one character at a time
# R13: [['110', '20', '4']]
print(sorted(aisles, key=int)) # compares each string as a number, but the list still holds the original strings
# R14: [['4', '20', '110']]

def check_cases(n): # creates a function called check_cases with a paramter called n
    try: # run the code inside; if a ValueError is raised in here, jump to except
        if n < 0: # checks if n is less than 0
            raise ValueError("negative cases") # if True, raise ValueError("negative cases")
        return n # if False, return n
    except ValueError: # catches the ValueError raised above and runs this block instead of crashing
        return "bad" # returns the string "bad"

print(check_cases(-2)) # prints the return of the function check_cases with n being -2
# R15: bad

def log_cases(n): # creates a function called log_cases with a parameter called n
    print("logged", n) # prints "logged" and n with a space between them. Commas in print() are fine, no error.

result = log_cases(7) # calls the function, which prints "logged 7" right now; it has no return, so result is None
# R16: Nothing is printed here since there is no return
print(result) # prints None
# R17a: logged 7
# R17b: None

# CORRECTIONS:
# R9: [('PL-01',), ('PL-03',)] - fetchall() returns a list, and each row inside it is a tuple, even with only one column
# R10: None - fetchone() returns None when no row matches. There's no empty tuple at all.
# R12: ['SKU-2001', 'SKU-2002', 'SKU-2003'] - sorted() on a dict only sees the keys, so I get a list of keys sorted alphabetically and the values are dropped
# R13: ['110', '20', '4'] - sorted() returns ONE new list and doesn't wrap it in another one. Strings compare character by character, and "1" < "2" < "4".
# R14: ['4', '20', '110'] - key=int sorts by number value, but the items stay strings. Still one list.