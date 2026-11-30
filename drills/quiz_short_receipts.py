# Run: python drills/quiz_short_receipts.py drills/receipts_nov28.csv
import sys # loads the sys module
import sqlite3 # loads the sql module
import csv # loads the csv module

if len(sys.argv) != 2: # checks if the length of sys.argv has exactly 1 argument after the script
    print("Usage: python drills/quiz_short_receipts.py <csv_path>", file=sys.stderr) # prints the usage message to the error stream
    sys.exit(2) # 2 = wrong usage

csv_file = sys.argv[1] # assigns the first argument to csv_file
rows = [] # assigns an empty list to rows
try: # try to open the csv file as f and create a reader to loop through each row then append a tuple to rows, if FileNotFoundError then move to the except and print the csv_file in f string and sys.exit(1)
    with open(csv_file, "r") as f: # opens the csv_file in read mode as f
        reader = csv.DictReader(f) # creats a csv DictReader for f
        for row in reader: # loops through each row in reader
            rows.append((row["po"], row["sku"], int(row["ordered"]), int(row["received"]))) # appends each item in each row as a tuple into rows
except FileNotFoundError: # if FileNotFoundError
    print(f"File not found: {csv_file}") # prints f string with the csv_file
    sys.exit(1) # 1 = File doesn't exist or is missing

conn = sqlite3.connect(":memory:") # opens a database only using RAM
cur = conn.cursor() # the cursor sends the SQL and holds the result
cur.execute("CREATE TABLE receipts (po TEXT, sku TEXT, ordered INTEGER, received INTEGER)") # creates a table called receipts which has the following columns and formats: po TEXT, sku TEXT, ordered INTEGER, received INTEGER
cur.executemany("INSERT INTO receipts VALUES (?, ?, ?, ?)", rows) # inserts the values from rows into the table with the following format: (?, ?, ?, ?)
conn.commit() # save the inserts

cur.execute("SELECT po, sku, ordered - received FROM receipts WHERE received < ordered ORDER BY po") # selects the po, sku, and ordered - received from the receipts table where received is less than ordered then sorts the results based on po
short_lines = cur.fetchall() # creates a list of tuples then assigns it to rows
for row in short_lines: # loops through each row in rows
    print(f"{row[0]} {row[1]} short by {row[2]}") # prints the f string with the indexes called upon in the row

cur.execute("SELECT COUNT(*) FROM receipts WHERE received < ordered") # counts the rows in receipts that have received less than ordered
short = cur.fetchone()[0] # assigns the first item of the tuple to short

cur.execute("SELECT COUNT(*) FROM receipts") # counts the total rows in receipts table
total = cur.fetchone()[0] # assigns the first item of the tuple to total
print(f"{short} of {total} lines short.") # prints the f string with short and total

if short > 0: # checks if short is greater than 0
    sys.exit(3) # 3 = csv has short lines
sys.exit(0) # 0 = success

# TESTS
# python drills/quiz_short_receipts.py
# python drills/quiz_short_receipts.py drills/nope.csv
# python drills/quiz_short_receipts.py drills/receipts_nov28.csv
# python drills/quiz_short_receipts.py drills/receipts_not_short_nov28.csv

# PREDICTIONS:
# python drills/quiz_short_receipts.py
# $LASTEXITCODE
# Usage: python drills/quiz_short_receipts.py <csv_path>
# 2

# python drills/quiz_short_receipts.py drills/nope.csv
# $LASTEXITCODE
# File not found: drills/nope.csv
# 1

# python drills/quiz_short_receipts.py drills/receipts_nov28.csv
# $LASTEXITCODE
# PO-61001 SKU-2210 short by 3
# PO-61002 SKU-1042 short by 7
# PO-61003 SKU-2210 short by 2
# 3 of 6 lines short.
# 3

# python drills/quiz_short_receipts.py drills/receipts_not_short_nov28.csv
# $LASTEXITCODE
# 0 of 3 lines short.
# 0