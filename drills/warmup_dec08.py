# Run: python drills/warmup_dec08.py
import re # loads the re module
import sqlite3 # loads the SQL module
import argparse # loads the argparse module
from dataclasses import dataclass # loads dataclass from dataclasses module


@dataclass # decorator that writes __init__ and __repr__
class BinSlot: # creates a class called BinSlot
    zone: str # field 1: zone as a string
    bin_code: str # field 2: bin_code as a string
    qty: int # field 3: qty as an integer


slot = BinSlot("Z2", "00315", 40) # BinSlot is made with the values in order: zone, bin_code, qty
print(slot.bin_code) # prints just the bin_code value as plain text
# W1: 00315
print(repr(slot.zone)) # prints the zone value with quotes
# W2: 'Z2'
print(slot) # prints the instance's repr
# W3: BinSlot(zone='Z2', bin_code='00315', qty=40)

m = re.search(r"PO-(\d+)", "Received PO-7781 at dock 2") # creates a regex pattern that will be searched on the string then the result is assigned to m
print(m.groups()) # prints a tuple of all the groups 
# W4: ('7781',)
print(m.group(1)) # prints the first capture group as a plain string
# W5: 7781

sku = ("SKU-3301",) # assigns a 1-item tuple to sku
print(sku[0]) # prints just the first item of the tuple
# W6: SKU-3301

conn = sqlite3.connect(":memory:") # opens a database only using RAM
cur = conn.cursor() # creates a cursor that sends the SQL and stores the result
cur.execute("CREATE TABLE bins (bin_code TEXT, qty INTEGER)") # creates a table called bins with the following columns and formats: bin_code TEXT, qty INTEGER
cur.executemany("INSERT INTO bins VALUES (?, ?)", [("A-01", 0), ("A-02", 14), ("A-03", 3)]) # inserts values into bins in the following format: (?, ?) with the values coming from the list of tuples. Each tuple is a new row in the table
cur.execute("SELECT bin_code FROM bins WHERE qty < ? ORDER BY bin_code", (5,)) # selects the bin_code for each row where the qty is less than 5 and then ordered from smallest to largest bin_code alphabetically
print(cur.fetchall()) # prints a list of 1-item tuples with all the bin_codes as the items
# W7: [('A1-01',), ('A-03',)]]
cur.execute("SELECT bin_code FROM bins WHERE qty > ?", (500,)) # select the bin_codes where the qty is greater than 500 which no rows match. This will just be an empty list
print(cur.fetchall()) # prints an empty list
# W8: []
cur.execute("SELECT qty FROM bins WHERE bin_code = ?", ("Z-99",)) # selects the qty where bin_code is equal to Z-99 which is None
print(cur.fetchone()) # fetches the match which is empty. Since we use fetchone it will output None
# W9: None
cur.execute("SELECT SUM(qty) FROM bins") # selects the sum of all qty from the bins table
print(cur.fetchone()) # fetches the sum as an integer then put it into a 1-item tuple
# W10: (17,)
conn.close() # closes the database

parser = argparse.ArgumentParser() # creates a argument parser called parser
parser.add_argument("path") # adds an argument called path
args = parser.parse_args(["data/bins_dec08.txt"]) # matches the string to the argument path and stores the result in args, so args.path holds the string
print(args.path) # prints the path that is stored inside args as plain text
# W11: data/bins_dec08.txt


def restock_needed(qty, reorder_point): # creates a function called restock_needed with two parameters called qty and reorder_point
    print(qty < reorder_point) # prints the boolean of qty < reorder_point


flag = restock_needed(3, 10) # runs the restock_needed function with the arguments (3, 10) then stores the reult in flag which is None. This does run the print line
# W12: True
print(flag) # prints whats stored in flag which is nothing so the print will be None
# W13: None

# CORRECTIONS:
# W7: [('A1-01',), ('A-03',)] - added a bracket to the end of the answer which isn't meant to be there