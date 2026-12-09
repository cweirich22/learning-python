# Run: python drills/quiz_dec05.py
import re # loads the re module
import sqlite3 # loads the SQL module
import argparse # loads the argparse module
from dataclasses import dataclass # loads dataclass from the dataclasses module


@dataclass # decorator that writes __init__ and __repr__
class Receipt: # creates a class called Receipt
    po: str # field 1 - po is a string
    sku: str # field 2 - sku is a string
    qty: int # field 3 is a integer


r = Receipt("PO-55013", "SKU-1042", 12) # calls Receipt with 3 arguments and creates a Receipt object
print(r) # prints the Receipt result stored in r
# A1: Receipt(po='PO-55013', sku='SKU-1042', qty=12)
print(r.sku) # prints the value of just sku from Receipt
# A2: Receipt(sku='SKU-1042',)
print(repr(r.sku)) # prints the repr of r.sku which adds quotes to sku
# A3: Receipt("sku=SKU-1042")

m = re.fullmatch(r"DOCK-(\d+)", "DOCK-07") # creates a regex that check for a fullmatch on the string
print(m.groups()) # prints a tuple of the capture groups
# A4: ('07',)
print(m.group(1)) # prints the string of group 1 capture group which removes the quotes
# A5: 07
print(int(m.group(1))) # prints the first capture group after converting the string to an integer which removes the leading 0
# A6: 7


def short_qty(ordered, received): # creates a function called short_qty with two parameters called ordered and received
    print(ordered - received) # prints ordered minus received


x = short_qty(10, 7) # runs the short_qty function with the two parameters then prints 10 minus 7 
# A7: 3
print(x) # prints what is stored in x which is None since the function had no return line
# A8: None

conn = sqlite3.connect(":memory:") # opens a database only using RAM
cur = conn.cursor() # creates a cursor, which is the object that runs the queries and holds their resutls
cur.execute("CREATE TABLE receipts (sku TEXT, qty INTEGER)") # creates a table called receipts which has the following columns and formats: sku TEXT, qty INTEGER
cur.executemany("INSERT INTO receipts VALUES (?, ?)", [("SKU-2210", 5), ("SKU-1042", 12), ("SKU-0442", 3)]) # inserts the tuples in the receipts table with each table being a row with the values being in the following format: (?, ?)
cur.execute("SELECT sku FROM receipts WHERE qty > ? ORDER BY sku", (4,)) # selects the sku from each row where the qty is greater than 4 with the order of the skus based on the sku in alphabetical order smallest to greatest
print(cur.fetchall()) # fetches all the skus for the rows that have a qty greater than 4 with the correct order in the tuple
# A9: ('SKU-1042', 'SKU-2210')
cur.execute("SELECT qty FROM receipts WHERE sku = ?", ("SKU-0442",)) # selects the qty for each row where the sku is equal to SKU-0442
print(cur.fetchone()) # fetches the rows that match the sku then puts into a 1-item tuple 
# A10: (3,)
cur.execute("SELECT SUM(qty) FROM receipts") # selects the sum of all qty in the receipts table
print(cur.fetchone()[0]) # prints just the first item in the 1-item tuple
# A11: 20
cur.execute("SELECT sku FROM receipts WHERE qty > ?", (100,)) # selects the sku for each row that has a qty greater than 100 which is None
print(cur.fetchall()) # fetches all the sku for each row that has a qty greater than 100 which gives an empty list
# A12: (,)
cur.execute("SELECT sku FROM receipts WHERE qty > ?", (100,)) # selects the sku for each row that has a qty greater than 100
print(cur.fetchone()) # fetches a 1-item tuple which contains the first match which gives None
# A13: (,)
conn.close() # closes the database

bin_code = "00420" # assigns a string to bin_code
print(bin_code) # prints the string as plain text
# A14: 00420
print((bin_code,)) # prints the bin_code as the first item in a 1-item tuple
# A15: ('00420',)


def check_qty(qty): # creates a function called check_qty with a parameter called qty
    if qty < 0: # checks if qty is less than 0
        raise ValueError(f"negative qty: {qty}") # if True then raise ValueError with the f string message
    return qty # if False, return the qty


try: # try the check_qty function with -3, this will raise ValueError so it skips to the except ValueError and prints caught
    check_qty(-3) # runs the check_qty function with -3
    print("ok") # this doesn't print since the previous line will raise a ValueError
except ValueError: # once ValueError is raised, proceed
    print("caught") # prints caught once the ValueError is raised
# A16: caught

parser = argparse.ArgumentParser() # creates a parser using argparse which will parse arguments
parser.add_argument("path") # adds a argument called path
args = parser.parse_args(["data/receipts_dec04.txt"]) # parses ONLY the list passed in (not the real command line), matches "data/receipts_dec04.txt" to the positional argument "path", and stores the result in a new namespace object called args, so args.path now holds the string "data/receipts_dec04.txt"
print(args.path) # prints the path to argsargs.path holds the value that was parsed 

# CORRECTIONS:
# A2: SKU-1042 - prints just the string which is plain text
# A3: 'SKU-1042' - prints the string with the quotes
# A9: [('SKU-1042',), ('SKU-2210',)] - makes a list of tuples which adds the brackets
# A12: [] - fetchall makes a list but with no tuples its just an empty list
# A13: None - never prints an empty tuple, this will just be None
# A17: data/receipts_dec04.txt - this prints the value that was parsed

# PART B: QUESTIONS
# B1. Why does pythonpath = ["src"] in pyproject.toml let pytest find po_recon, but python -m po_recon.cli still fails? What's the fix in PowerShell?
# pytest will use the default directories without opening any subfolders, when we use pythonpath = ["src"] it tells pytest to go into the folder. Not sure on the second part of the question.
# B2. How does return 3 inside main() become the number $LASTEXITCODE shows? What does raise SystemExit(main()) have to do with it?
# The gets the return which is 3 and SystemExit will use that number as the exit code. Running $LASTEXITCODE will output 3
# B3. Why does parse_file return a (good, bad) tuple instead of printing the bad lines itself? Why is that easier to test?
# We can run the test on the entire tuple which includes the good and bad list. In one test we can check both.
# B4. What does capsys give you in a test? And why does the no-arguments test need pytest.raises(SystemExit) instead of checking what main([]) returns?
# Not sure what capsys does of the top of my head. No arguments will raise an error right away so we can check for SystemExit knowing the output will be the same everytime.
# B5. Why does main(argv=None) take argv as a parameter instead of reading sys.argv directly?
# Not sure.

# PART B: CORRECTIONS
# B1: `pythonpath = ["src"]` lives in pytest's settings, so **only pytest** reads it. It's not about pytest refusing to look in subfolders. pytest adds `src` to the list
# of places Python searches for imports. Plain `python` never reads pyproject.toml, so `python -m po_recon.cli` can't find `po_recon`. The fix in PowerShell is
# `$env:PYTHONPATH = "src"` before the command, which is the first half of your `cli.py` run line.
# B3: Checking both lists in one test is a side effect, not the reason. The reason is that a function that **returns data** can be tested with a plain `assert good == [...]`
# and `assert bad == [(3, "...")]`, with no need to capture printed output. It also keeps parsing separate from display: `parse_file` only parses, and `cli.py` decides what
# to print. That means the same function works in a CLI, a test, or a future report.
# B4: `capsys` captures everything your code printed during the test. `capsys.readouterr().out` gives it to you as one string, so you can `assert "4 good, 0 bad" in out`.
# As for `main([])`, it **never returns** anything. argparse sees the missing `path`, raises `SystemExit(2)` inside `parse_args`, and `main` stops right there. Without
# `pytest.raises(SystemExit)`, that exception crashes the test. With it, you catch the exception and check `excinfo.value.code == 2`.
# B5: If `main` read `sys.argv` directly, a test would have to fake the real command line. With `argv` as a parameter, a test just calls `main(["somefile.txt"])` or
# `main([])` and passes in any arguments it wants. When you run the real script, `argv` is `None`, and `parse_args(None)` falls back to the real `sys.argv`. That one
# parameter is what makes your 4 `test_cli.py` tests possible.