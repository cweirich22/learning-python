# Run: python drills/quiz_dec08_retake.py
import re # loads the re module
import sqlite3 # loads the SQL module
import argparse # loads the argparse module
from dataclasses import dataclass # loads the dataclass decorator from dataclasses


@dataclass # decorator that writes __init__ and __repr__ for the class
class Shipment: # creates a class called Shipment
    carrier: str # field 1: carrier which is a string
    tracking: str # field 2: tracking which is a string
    cartons: int # field 3: cartons which is a integer


s = Shipment("UPS", "1Z0042", 6) # creates a Shipment with the values. first values goes into carrier, second value goes into tracking, and theird value goes into cartons
print(s) # prints the instances repr
# A1: Shipment(carrier='UPS', tracking='1Z0042', cartons=6)
print(s.tracking) # prints the tracking value as plain text
# A2: 1Z0042
print(repr(s.carrier)) # print the repr of the carrier value with the quotes
# A3: 'UPS'

m = re.fullmatch(r"BIN-(\d+)-(\w)", "BIN-012-C") # creates a regex that looks for a fullmatch of the string
print(m.groups()) # prints a tuple of the capture groups
# A4: ('012', 'C')
print(m.group(1)) # prints the first capture group as plain text
# A5: 012
print(int(m.group(1))) # prints the first capture group as an integer which removes the leading 0
# A6: 12


def pallets_left(total, shipped): # creates a function called pallets_left with two parameters called total and shipped
    return total - shipped # returns total - shipped


y = pallets_left(9, 4) # runs pallets_left with the two arguments then stores the return in y
print(y) # prints what's stored in y
# A7: 5
z = print(pallets_left(9, 4)) # runs the pallets_left function with the two arguments then prints the return, then stores print return value in Z which is None
# A8: 5
print(z) # prints whats stored in z
# A9: 5

conn = sqlite3.connect(":memory:") # opens a database only using RAM
cur = conn.cursor() # creates a cursor which will store the result
cur.execute("CREATE TABLE picks (sku TEXT, qty INTEGER)") # creates a table called picks with the following columns and formats: sku TEXT, qty INTEGER
cur.executemany("INSERT INTO picks VALUES (?, ?)", [("SKU-7001", 2), ("SKU-3002", 9), ("SKU-5003", 6)]) # inserts the values in the tuples into picks with each tuple being a row using the format (?, ?)
cur.execute("SELECT sku FROM picks WHERE qty > ? ORDER BY sku", (5,)) # selects the skus where the qty is greater than 5 then ordered by sku alphabetically smallest to greatest
print(cur.fetchall()) # prints a list of 1-item tuples containing the skus
# A10: [('SKU-3002',), ('SKU-5003',)]
cur.execute("SELECT qty FROM picks WHERE sku = ?", ("SKU-7001",)) # selects the qtys where the sku is equal to SKU-7001 and keeps them in the original order
print(cur.fetchone()) # fetches a single 1-item tuple
# A11: (2,)
cur.execute("SELECT COUNT(*) FROM picks") # counts the total rows in the picks table
print(cur.fetchone()[0]) # fetches the 1-item tuple then grabs only the first item
# A12: 3
cur.execute("SELECT sku FROM picks WHERE qty = ?", (0,)) # selects skus where the qty is equal to 0 and keeps original order
print(cur.fetchall()) # prints a list of all the 1-item tuples that match qty of 0. this results in an empty list
# A13: []
cur.execute("SELECT sku FROM picks WHERE qty = ?", (0,)) # selects the skus where the qty is equal to 0
print(cur.fetchone()) # fetches a 1-item tuple but there is zero rows that match a qty of 0 so the result is None
# A14: None
conn.close() # closes the database

loc = "07105" # assigns a string to loc
print([loc]) # prints loc in a 1-item list
# A15: ['07105']

try: # try to convert 12a into an integer and if successful print parsed, if ValueError then print bad qty
    qty = int("12a") # convert 12a into an integer which raises ValueError
    print("parsed") # print parsed if 12a is able to convert into an integer which raises ValueError so this print is skipped
except ValueError: # goes here if ValueError
    print("bad qty") # prints bad qty if ValueError was raised
# A16: bad qty

parser = argparse.ArgumentParser() # creates an argument parser and calls it parser
parser.add_argument("path") # adds an argument to parser called path
args = parser.parse_args(["data/picks_dec08.txt"]) # parses the string to the path argument
print(args.path) # prints the args.path which is the string that was parsed
# A17: data/picks_dec08.txt

# CORRECTIONS:
# A9: None - the print is stored in z, not the return. This will then print None

# QUESTIONS:
# 1. `python -m pytest` finds `po_recon`, but `python -m po_recon.cli data\po_lines.txt` fails with ModuleNotFoundError unless you first run `$env:PYTHONPATH = "src"`. Which setting does each one read (or not read), and why does that cause the difference?
# pytest will look in every folder and subfolder while the second only looks at the folder called on which was po_recon. since po_recon is inside src it doesn't look through anything inside src. for the second you must enter the environment.
# 2. What exactly does `capsys.readouterr().out` give you? Why is `assert "4 good, 0 bad" in output` the right check, and why would `== "4 good, 0 bad"` fail?
# capsys.readouterr().out gives the out error code. This is the right check since this is not stored but rather just a output, the only way to check this is by checking the capsys.readouterr().out
# 3. Give two reasons `parse_file` *returns* `(good, bad)` instead of printing them.
# This makes it so when we call on the function we can have a stored value and use it for other scripts. Can't think of the other reason
# 4. In `def main(argv=None)`, what does `parser.parse_args(argv)` read when argv is `None`, and what does it read when a test passes `["po.txt"]`? Why does that matter for testing?
# This makes it easy to test what the exit code will be for no arguments but can also test when there is an argument. Matters for testing because there might be no arguments ran while times may come where there will be arguments used so they need to be accounted for
# 5. Why does `main([])` end in `SystemExit` with code 2 instead of returning a number, and why does that mean your test needs `pytest.raises(SystemExit)` while the missing-file test can just `assert main([...]) == 1`?
# This specifically will show that the systemexit happened right away since there was no argument used for main. file not found is for a non existing file while no file at all isn't the same.
# CORRECTIONS:
# 1: Two different programs read two different settings.
#    - **pytest** reads `pyproject.toml`. The line `pythonpath = ["src"]` tells pytest to add `src` to the import search path, which is why `import po_recon` works there.
#    - **Plain `python` never reads pyproject.** It only searches the current folder, the standard library, installed packages, and anything in the `PYTHONPATH` environment 
#      variable. `po_recon` lives inside `src`, which isn't on that list, so you get ModuleNotFoundError. Setting `$env:PYTHONPATH = "src"` adds it.
# 2: `capsys.readouterr().out` is a **string of everything your code printed** during the test, newlines included. It is *not* an error code. Exit codes come from `main()`'s return value, which is a separate thing.
#    - The output has more than one line, for example `"4 good, 0 bad\n"` plus any other lines. So `== "4 good, 0 bad"` fails because the full string isn't exactly that.
#    - `in` checks that the text appears somewhere inside the string.
# 3: **Testable:** a test can `assert good == [...]` on a returned value. You can't assert on something that was only printed.
#    **Reusable:** `main()` or other code can use the lists to count them, print them, or save them to a database. If the function printed instead, the data would be gone the moment it hit the screen.
# 4: It depends on what `argv` is:
#    - **When `argv` is `None`:** argparse reads `sys.argv[1:]`, which is the real words typed after the script name in the terminal.
#    - **When a test passes `["po.txt"]`:** argparse reads *that list* and ignores the terminal completely.
#    - **Why it matters:** tests can feed `main()` fake command lines without anyone actually typing them in a terminal. Your answer described what you can test, not what `parse_args` reads.
# 5: It has to do with how `main([])` ends:
#    - With `[]`, the required `path` argument is missing. **argparse itself** prints a usage error and **raises `SystemExit(2)`**. It's an exception, so `main` never reaches its `return` line, and there's no number to compare.
#    - That's why the test needs `pytest.raises(SystemExit)` to catch the exception, and then checks `excinfo.value.code == 2`.
#    - The missing-file case is different. argparse is happy because a path was given, and *your* code catches the missing file and `return 1`s normally. A plain `assert main([...]) == 1` works there.
