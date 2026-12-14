# Run: python drills/quiz_dec05_build/dock_log.py drills/quiz_dec05_build/dock_sample.txt
from dataclasses import dataclass # loads dataclass from dataclasses module
import re # loads the re module
import argparse # loads the argparse module
from pathlib import Path # loads Path from the pathlib module

@dataclass # decorator that autowrites __init__ and __repr__
class DockReceipt: # creates a class called DockReceipt
    dock: int # field1: dock as an integer
    sku: str # field 2: sku as a string
    qty: int # field 3: qty as an integer


DOCK_RE = re.compile(r"DOCK-(?P<dock>\d{2}),SKU-(?P<sku>\d{4}),QTY=(?P<qty>\d+)") # creates a reusable regex pattern with named capture groups and assigns it to DOCK_RE

def parse_dock_line(line): # creates a function called parse_dock_line with a parameter called line
    match = DOCK_RE.fullmatch(line.strip()) # uses fullmatch to check line.strip() with DOCK_RE then assigns the result to match
    if not match: # checks if match has no match
        raise ValueError(f"bad dock line: {line!r}") # if True, raise ValueError with a f string message with line (!r shows the values repr, with quotes and hidden characters visible)
    return DockReceipt(int(match.group("dock")), match.group("sku"), int(match.group("qty"))) # if False, return the DockReceipt using the named capture groups while also converting dock and qty to an integer

def totals_by_dock(receipts): # creates a function called totals_by_dock with a parameter called receipts
    totals = {} # stores an empty dictionary in totals
    for receipt in receipts: # loops through each receipt in receipts
        if receipt.dock not in totals: # checks if the dock in the DockRecipt instance is not in totals
            totals[receipt.dock] = receipt.qty # if not then add the dock along with the qty as the value
        else: # if the dock is already in the totals dictionary then add the qty of that instance to the total in totals
            totals[receipt.dock] += receipt.qty # adds the qty to the total value of the dock instance
    return totals # returns the totals dictionary

def main(argv=None): # creates a function called main which sets argv=None which means use the command line arguments unless there are manually assigned arguments
    good = [] # stores an empty list in good
    bad = [] # stores an empty list in bad
    parser = argparse.ArgumentParser() # creates an argument parser using argparse then assigning it to parser
    parser.add_argument("path") # adds an argument using argument parser called "path"
    args = parser.parse_args(argv) # parses argv (or the real command line when argv is None) and stores the result in args, an object that holds the path as args.path
    path = Path(args.path) # turns the plain string from argparse into a Path then stores the object in path
    if not path.exists(): # checks if the path doesn't exists
        print(f"error: file not found: {path}") # if True, print f string with the path
        return 1 # return 1 which means file not found error
    with path.open() as f: # if the path exists then open the file as f
        for line_number, text in enumerate(f, start=1): # loops through the line_number and text in f using enumerate which pairs each line with a counter which starts a 1
            text = text.strip() # strips the text then stores it in text
            if not text: # checks if text is empty
                continue # if True, then continue to the next instance of the loop
            try: # try running the text through the parse_dock_line function then store the return in receipt, append the receipt to good, if the parse_dock_line raises ValueError then append the line_number and text to bad list as a tuple
                receipt = parse_dock_line(text) # runs text as an agurment in the parse_dock_line function then storest the return in receipt
                good.append(receipt) # appends the receipt to the good list
            except ValueError: # go here if ValueError was raised when running parse_dock_line function
                bad.append((line_number, text)) # appends the line_number and text to bad list as a tuple
    totals = totals_by_dock(good) # runs the good list through the totals_by_dock function then stores the return in totals
    ordered = sorted(totals) # makes a list of dock keys in order then stores them in ordered
    for dock in ordered: # loops through each dock in ordered
        qty = totals[dock] # assigns the dock value in totals dictionary to qty
        print(f"DOCK {dock}: {qty}") # prints f string with dock and qty
    for line_number, text in bad: # loops through the line_number and text in bad list
        print(f"line {line_number}: {text}") # prints f string with line_number and text
    if len(bad) > 0: # checks if the length of bad list is greater than 0
        return 3 # if True, return 3 which means theres bad lines
    return 0 # return 0 if there is no bad lines

if __name__ == "__main__": # only run main when the file is launched directly
    raise SystemExit(main()) # raises SystemExit with the argument being what main returns. No argument in main means the argument will use all the arguments from the command line as main has argv=None

# PREDICTIONS:
# DOCK 12: 26
# DOCK 15: 13
# line 1: DOCK-,SKU-1111,QTY=5
# 3