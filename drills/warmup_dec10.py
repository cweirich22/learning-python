# Run: python drills/warmup_dec10.py
# Warm-up Dec 10. Part A: predict every printed line on the label line below it (pass is 11/13). Part B: closed-book explain-why gate at the bottom (pass is 4/5). No notes, no running anything for Part B.

import re # loads the re module
import sqlite3 # loads pythons built-in module for SQLite databases

on_hand = {"D-14": 8, "A-05": 0, "C-20": 25} # stores a dictionary with three pairs inside on_hand
for bin_code in sorted(on_hand): # loops through each bin_code in a sorted on_hand list
    print(bin_code, on_hand[bin_code]) # prints the key and value pair as plain text
# W1-W3 (3 lines):
# A-05 0
# C-20 25
# D-14 8

print(sorted(on_hand)) # creates a sorted list of the keys
# W4: ['A-05', 'C-20', 'D-14']

print(sorted(on_hand.items())) # creates a sorted list of the key and value pairs in tuples
# W5: [0, 8, 25]

for bin_code, qty in on_hand.items(): # loops over a sorted list of keys
    if qty == 0: # checks if qty is equal to 0
        print("EMPTY", bin_code) # if True, print EMPTY with the bin_code
# W6: EMPTY A-05

totals = {} # stores an empty dictionary in totals
for sku, qty in [("SKU-1042", 5), ("SKU-2210", 3), ("SKU-1042", 7)]: # unpacks each tuple with first item being sku and second item being qty
    if sku in totals: # checks if the sku is inside totals
        totals[sku] = totals[sku] + qty # if True, add the qty to the current value
    else: # if sku not in totals
        totals[sku] = qty # add the sku and qty to the totals dictionary
print(totals) # prints the dictionary
# W7: {'SKU-1042': 12, 'SKU-2210': 3}

m = re.fullmatch(r"PO-(\d{5}),(SKU-\d{4})", "PO-55120,SKU-0091") # uses a regex pattern to check for a fullmatch on the string, the match is then stored in m
print(m.groups()) # prints a tuple of all the capture groups
# W8: ('55120', 'SKU-0091')
print(m.group(2)) # prints the second capture group
# W9: SKU-0091

conn = sqlite3.connect(":memory:") # opens a database only using RAM
conn.execute("CREATE TABLE stock (sku TEXT, qty INTEGER)") # creates a table called stock with the following columns and formats: sku TEXT, qty INTEGER
conn.execute("INSERT INTO stock VALUES (?, ?)", ("SKU-0091", 4)) # inserts the values into the table in the following format: (?, ?)
conn.execute("INSERT INTO stock VALUES (?, ?)", ("SKU-0013", 9)) # inserts the values into the table in the following format: (?, ?)
print(conn.execute("SELECT sku FROM stock ORDER BY sku").fetchall()) # fetches the sku in each row and orders them by sku, creates a list of 1-item tuples with just the skus as the item
# W10: [('SKU-0013',), ('SKU-0091',)]
print(conn.execute("SELECT qty FROM stock WHERE sku = ?", ("SKU-0091",)).fetchone()) # fetches one qty where the sku is equal to SKU-0091 then puts it into a 1-item tuple
# W11: (4,)
print(conn.execute("SELECT qty FROM stock WHERE sku = ?", ("SKU-9999",)).fetchone()) # fetches one qty where the sku is equal to SKU-9999 then puts it into a 1-item tuple, with no match then there is no tuple and the output is just None
# W12: None

def label(bin_code): # creates a function called label with a parameter called bin_code
    print("checking", bin_code) # prints both values
    return bin_code + "!" # returns bin_code with ! added on to the end

result = label("A-05") # runs the finction with A-05 as the argument, this will print checking A-05 then store the return inside result
# W13: checking A-05

# CORRECTIONS:
# W5: [('A-05', 0), ('C-20', 25), ('D-14', 8)] - items will include the key and the value as a tuple

# ---------------- PART B: GATE RETAKE (closed book; answer each in 1-3 sentences in your own words) ----------------
# B1: In po-reconciliation-engine, why does `python -m pytest -v` find po_recon with no setup, but `python -m po_recon.cli data/po_lines.txt` in a fresh PowerShell window fails until you run $env:PYTHONPATH = "src"? Name the exact file and the exact setting that pytest reads.
# B1 answer: pytest will look through pyproject.toml to know where to look and uses pythonpath = ["src"]. po_recon is inside src so without running $env:PYTHONPATH = "src" the command will not look inside that folder.
# B2: In a CLI test, what does capsys.readouterr().out hold, and why do you assert on .out instead of checking the return value for the printed text?
# B2 answer: holds the error output of the CLI which is not a returned value, only the error output has this
# B3: Why does parse_file RETURN (good, bad) instead of printing the lines itself? Give two reasons.
# B3 answer: this allows to use the good and bad rather than just reading it. we can create other functions on these lists while also making tests using good and bad
# B4: main(argv=None) calls parser.parse_args(argv). What does parse_args read when argv is None, what does it read when a test passes a list like ["data/po_lines.txt"], and why does that make main testable?
# B4 answer: when argv is none it will read the arguments in the command line directly after the script. this makes main testable since we can pass whatever argument in we want to test along with just using the arguments in the command line
# B5: Missing arguments end with SystemExit code 2, but a missing file ends with return 1. Who produces each one (argparse or your code), and how does a pytest test check each one differently?
# B5 answer: missing arguments ends with systemexit code 2 from argparse while missing file returning 1 is the code. pytest checks if the path exists for a missing file while argparse looks for an added path argument.

# CORRECTIONS:
# B2: `.out` is **not** error output. It holds everything the code printed normally with `print()` (stdout). Error output (stderr) is in `.err`. You assert on `.out` because `main` returns only the exit code number. 
#     The printed text isn't returned, it goes to the screen, and capsys captures it so the test can check it.
# B5: **Code 2** isn't returned. It's **raised**, so the test catches it: `with pytest.raises(SystemExit) as exc: main([])`, then, **outside** the with block, `assert exc.value.code == 2`.
#     **Code 1** is a normal return value, so the test just compares it: `assert main([str(tmp_path / "nope.txt")]) == 1`.
#     The rule: **raised means `pytest.raises`, returned means `assert ... == `.