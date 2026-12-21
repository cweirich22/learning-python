# Run: python drills/quiz_dec19.py data/inbound.txt SKU-2088
import sys # loads the sys module
import re # loads the re module
import sqlite3 # loads the built-in python SQLite module
import argparse # laods the argparse module
import subprocess # loads the subprocess module

print(sys.argv[2]) # prints the second argument after the script
# Q1: SKU-2088

parser = argparse.ArgumentParser() # creates an argument parser and assigns it to parser
parser.add_argument("file") # adds an argument "file" using parser
parser.add_argument("--min-short", type=int, default=1) # adds an argument "--min-short" which is an integer and has a default value of 1 using parser
args = parser.parse_args(["data/shipments.txt", "--min-short", "5"]) # parses the args in the list using parser and stores them inside args
print(args) # prints the Namespace object
# Q2: ['data/shipments.txt', 5]
print(type(args).__name__) # prints the type of args as a plain string
# Q3: list

shorts = {"SKU-5866": 4, "SKU-0420": 9, "SKU-1111": 9} # stores a dictionary inside shorts
key_fn = lambda pair: (-pair[1], pair[0]) # creates a key using lambda pair with the order based opposite sign on each value so the order is largest to smallest then the keys are the tiebreaker from A-Z
print(key_fn(("SKU-1042", 13))) # prints the tuple with the lambda, placing the value in front as a negative with the key as the second item in the tuple
# Q4: (-13, 'SKU-1042')
print(sorted(shorts)) # creates a sorted list of the keys inside shorts as strings
# Q5: ['SKU-0420', 'SKU-1111', 'SKU-5866']
print(sorted(shorts.items(), key=key_fn)) # creates a sorted list of tuples based on the key and value pairs in the shorts dictionary, sorting is done based on key_fn
# Q6: [(-9, 'SKU-0420'), (-9, 'SKU-1111'), (-4, 'SKU-5866')]

def format_bin(bin_code, qty): # creates a function called format_bin with two parameters called bin_code and qty
    return f"BIN {bin_code}: {qty}" # returns f string with the bin_code and qty

format_bin("A-05", 12) # returns the f string but doesnt print it or store it
# Q7: Nothing
print(format_bin("A-05", 12)) # prints the return of calling format_bin with "A-05" AND 12
# Q8: BIN A-05: 12

print(list(enumerate(["PO-10", "PO-20"], start=1))) # creats a list of tuples with enumerate and the string as the items in the tuples. the count starts at 1
# Q9: [(1, 'PO-10'), (2, 'PO-20')]

m = re.search(r"SKU-(\d+)", "dock line SKU-0812 ok") # uses a regex pattern to search for a match in the string then stores the result in m
print(m.group(0)) # prints the entire match
# Q10: SKU-0812
print(m.groups()) # prints the capture groups as a tuple
# Q11: [('0812',)]

conn = sqlite3.connect(":memory:") # opens a database only using RAM
cur = conn.cursor() # creates a cursor for the conenction
cur.execute("CREATE TABLE skus (sku TEXT PRIMARY KEY, category TEXT)") # creates a table called skus with the following columns and formats: sku TEXT PRIMARY KEY, category TEXT
cur.execute("CREATE TABLE receipts (receipt_id INTEGER, sku TEXT, qty INTEGER)") # creates a table called receipts with the following columns and formats: receipt_id INTEGER, sku TEXT, qty INTEGER
cur.executemany( # inserts the tuples as values in the skus table in the following format: (?, ?)
    "INSERT INTO skus VALUES (?, ?)", # calls to insert values into the skus table in the following format: (?, ?)
    [
        ("SKU-1042", "packing"), # first tuple inserted as values into the skus table
        ("SKU-2088", "labels"), # second tuple inserted as values into the skus table
        ("SKU-3099", "pallets"), # third tuple inserted as values into the skus table
    ],
)
cur.executemany( # inserts the tuples as values in the receipts table in the following format: (?, ?, ?)
    "INSERT INTO receipts VALUES (?, ?, ?)", # calls to insert values into the receipts table in the following format: (?, ?, ?)
    [
        (1, "SKU-1042", 20), # first tuple inserted as values into the receipts table
        (2, "SKU-2088", 15), # second tuple inserted as values into the receipts table
        (3, "SKU-1042", 30), # third tuple inserted as values into the receipts table
        (4, "SKU-2088", 5), # fourth tuple inserted as values into the receipts table
    ],
)

print( # prints the result
    cur.execute( # executes the following: selects the receipt_id, sku, and qty from the receipts table and category from skus table. assigns receipts as r. assigns skus as s and joins the r.sku thats equal to s.sku. ordered by r.receipt_id from smallest to largest
        """
        SELECT r.receipt_id, r.sku, s.category, r.qty
        FROM receipts AS r
        INNER JOIN skus AS s ON r.sku = s.sku
        ORDER BY r.receipt_id
        """
    ).fetchall() # creates a list of tuples with the results
)
# Q12: [(1, 'SKU-1042', 'packing', 20), (2, 'SKU-2088', 'labels', 15), (3, 'SKU-1042', 'packing', 30), (4, 'SKU-2088', 'labels', 5)]

print( # prints the result
    cur.execute( # executes the following: selects the sku and total qty from receipts, combine the qty for each matching sku, then order based on qty from largest to smallest with sku A-Z tiebreaker
        """
        SELECT sku, SUM(qty)
        FROM receipts
        GROUP BY sku
        ORDER BY SUM(qty) DESC, sku ASC
        """
    ).fetchall() # cerates a list of tuples as the results
)
# Q13: [('SKU-1042', 50), ('SKU-2088', 20)]

print( # prints the results
    cur.execute( # executes the following: assigns the sku table as s and the receipts table as r, then selects the s.sku that matches "SKU-3099", then checks for the sku in the receipts table which has no match
        """
        SELECT s.sku
        FROM skus AS s
        INNER JOIN receipts AS r ON r.sku = s.sku
        WHERE s.sku = ?
        """,
        ("SKU-3099",),
    ).fetchall() # creates an empty list
)
# Q14: []

print( # pritns the results
    cur.execute( # executes the following: selects the total count from receipts where the qty is greater than or equal to 15
        "SELECT COUNT(*) FROM receipts WHERE qty >= ?",
        (15,),
    ).fetchone() # create a 1-item tuple with the item being the count
)
# Q15: (3,)

conn.close() # closes the connection

try: # try running the subprocess with check=True then print ok if no CalledProcesError. assign the CalledProcessError as e then print f string with e.returncode
    subprocess.run( # runs the subprocess
        [sys.executable, "-c", "import sys; sys.exit(2)"], # runs the string as python code with sys.exit(2)
        check=True, # check is set to True which stores the exitcode and raises the CalledProcessError 
    )
    print("ok") # skipped
except subprocess.CalledProcessError as e: # CalledProcessError was raised so run the code block with CalledProcessError as e
    print(f"caught:{e.returncode}") # prints the f string with e.returncode
# Q16: caught:2


# CORRECTIONS:
# Q2: Namespace(file='data/shipments.txt', min_short=5) - args always prints the Namespace object
# Q3: Namespace - the type is Namespace which is an object
# Q6: [('SKU-0420', 9), ('SKU-1111', 9), ('SKU-5866', 4)] - uses the key but the output will not be the lambda itself so the tuple item order is the original
# Q11: ('0812',) - groups is always a single tuple of the capture groups, not a list of tuples

# SCORE: 12/16