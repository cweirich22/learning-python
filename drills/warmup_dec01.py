# Run: python drills/warmup_dec01.py
import re # loads the re module
import sqlite3 # loads the SQL module
import subprocess # loads the subprocess module
import sys # loads the sys module

m = re.search(r"DOCK-(\d+)", "Trailer at DOCK-12 unloading") # creates a regex that is searching for a match in the string then stores the match in m
print(m.groups()) # prints the tuple of the capture groups in m
# R1: ('12',)
print(m.group(1)) # prints the first capture group in m
# R2: 12
print(m.group(1) + "5") # prints the first capture gorup in m and concatenates it with a string
# R3: 125

conn = sqlite3.connect(":memory:") # opens a database only using RAM
conn.execute("CREATE TABLE pallets (pallet TEXT, sku TEXT, qty INTEGER)") # creates a table called pallets with columns with the following formats: pallet TEXT, sku TEXT, qty INTEGER
conn.executemany( # inserts multiple rows into the pallets table using the list of tuples which match the (?, ?, ?) placeholders
    "INSERT INTO pallets VALUES (?, ?, ?)",
    [("PL-07", "SKU-500", 40), ("PL-02", "SKU-500", 0), ("PL-11", "SKU-610", 15)],
)
rows = conn.execute("SELECT pallet FROM pallets WHERE sku = ? ORDER BY pallet", ("SKU-500",)).fetchall() # selects the pallet from pallets where the sku is equal to "SKU-500" and orders the rows based on the pallet then fetches all the rows and stores them in rows
print(rows) # prints the list of tuples in rows
# R4: [('PL-02',), ('PL-07',)]
count = conn.execute("SELECT COUNT(*) FROM pallets WHERE qty > ?", (0,)).fetchone() # counts the rows in pallets where the qty is greater than 0 then fetches the first row and stores it in count
print(count) # prints the tuple in count
# R5: (2,)
print(count[0] * 10) # prints the first index of the tuple in count and multiplies it by 10
# R6: 20
missing = conn.execute("SELECT qty FROM pallets WHERE pallet = ?", ("PL-99",)).fetchone() # selects the qty from pallets where the pallet is equal to "PL-99" then fetches the first row and stores it in missing
print(missing) # prints the tuple in missing
# R7: None
total = conn.execute("SELECT SUM(qty) FROM pallets").fetchone()[0] # selects the sum of qty from pallets then fetches the first row and gets the first index of the tuple and stores it in total
print(total) # prints the total of qty from pallets
# R8: (55,)

holds = {"SKU-610": 3, "SKU-120": 9, "SKU-500": 1} # creates a dictionary called holds 
print(sorted(holds)) # prints the sorted list of keys in holds
# R9: ['SKU-120', 'SKU-500', 'SKU-610']
ranked = sorted(holds.items(), key=lambda pair: -pair[1]) # sorts the holds dictionary based on the values in descending order and stores it in ranked
print(ranked) # prints the list of tuples in ranked
# R10: [('SKU-120', 9), ('SKU-610', 3), ('SKU-500', 1)]
print(ranked[0]) # prints the first tuple in ranked
# R11: ('SKU-120', 9)

doors = ["30", "7", "115"] # creates a list called doors
print(sorted(doors)) # prints the sorted list of strings in doors 
# R12: [['115', '30', '7']]
print(sorted(doors, key=int)) # prints the sorted list of strings in doors but uses the int function to sort them as integers
# R13: [['7', '30', '115']]

def flag_short(n): # creates a function called flag_short with a parameter called n
    print("short", n) # prints the string "short" and the value of n

result = flag_short(4) # runs the function flag_short with the value of 4 and stores the result in result
# R14: Nothing prints here as the print is stored int he funciton
print(result) # prints None since there was no return in the function
# R15a: short 4
# R15b: None

def check_qty(qty): # creates a function called check_qty with a parameter called qty
    if qty < 0: # checks if qty is less than 0
        raise ValueError("negative qty") # if True then raise ValueError("negative qty")
    return qty # if False, return qty

try: # runs the check_qty function with a value of -2 and if the ValueError is raised then print the string "caught:" and the error message
    check_qty(-2) # runs the check_qty funciton with a value of -2 which raises a ValueError
    print("ok") # if the ValueError is not raised then print "ok"
except ValueError as e: # if the ValueError is raised then store the error message in e
    print("caught:", e) # prints the string "caught:" and the error message stored in e
# R16: caught: negative qty

r = subprocess.run([sys.executable, "-c", "import sys; sys.exit(3)"]) # starts a separate program and runs on the same python as this file then stops the program with exit code 3
print(r.returncode) # prints the returncode of r
# R17: 3

# CORRECTIONS:
# R8: 55 - Simple miss, at the end of the line it calls on fetchone()[0] which will only store the integer inside total. So when printed it will not be a tuple
# R12: ['115', '30', '7'] - Only one set of brackets for the list
# R13: ['7', '30', '115'] - Only one set of brackets for the list
