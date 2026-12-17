# Run: python drills/quiz_dec12_build/putaway_totals.py drills/quiz_dec12_build/putaway_sample.txt
# python -m pytest drills/quiz_dec12_build -v

from dataclasses import dataclass # loads dataclass from the dataclasses module
import re # loads the re module
import argparse # loads the argparse module

@dataclass # decorator that auto-writes the __init__, __repr__, and __eq__
class PutawayLine: # creates a class called PutawayLine
    bin_code: str # field 1: bin_code which is a string
    sku: str # field 2: sku which is a string
    qty: int # field 3: qty which is an integer

def parse_putaway_line(text): # creates a function called parse_putaway_line with a parameter called text
    PUTAWAY_RE = re.compile(r"BIN=(?P<bin_code>\w-\d{2}) SKU=(?P<sku>SKU-\d{4}) QTY=(?P<qty>\d+)") # creates a reusable regex pattern with named capture groups then stores the pattern in PUTAWAY_RE
    result = re.fullmatch(PUTAWAY_RE, text.strip()) # runs the PUTAWAY_RE regex pattern on text.strip() to look for a fullmatch then stores the result in result
    if result is None: # checks if None is stored inside result
        return # returns None
    return PutawayLine(result.group("bin_code"), result.group("sku"), int(result.group("qty"))) # returns the PutawayLine with the values bin_code, sku, and qty

def parse_file(path): # creates a function called parse_file with a parameter called path
    good = [] # stores an empty list in good
    bad = [] # stores an empty list in bad
    with open(path, "r") as f: # opens the path in read mode as f
        for line_number, line in (enumerate(f, start=1)): # assigns line_number to the first item of the tuple and line as the second item of the tuple with enumerate counting the line in f starting with 1 while line being the line of text in f
            if line.strip() != "": # checks if line.strip() isn't blank
                result = parse_putaway_line(line) # runs the parse_putaway_line function on line then stores the result in result
                if result is None: # checks if result is equal to None
                    bad.append((line_number, line.strip())) # if True, append the line_number and line.strip() as a tuple in the bad list
                else: # if False
                    good.append(result) # appends the PutawayLine stored in result to the good list
            else: # if the line is blank
                continue # move to the next line
    return (good, bad) # returns a tuple of the good list as item one and bad list as item 2

def totals_by_bin(lines): # creates a function called totals_by_bin with a parameter called lines
    totals = {} # stores an empty dictionary in totals
    for line in lines: # loops through each line in lines
        if line.bin_code not in totals: # checks if the bin_code in the line is not a key in the totals dictionary
            totals[line.bin_code] = line.qty # creates the bin_code as a key with the value being the qty
        else: # if the key already exists
            totals[line.bin_code] += line.qty # adds the qty to the values of the key
    return totals # returns the totals dictionary

def main(argv=None): # creates a function called main which uses the command line argument if none is provided
    parser = argparse.ArgumentParser() # assigns an argument parser to parser
    parser.add_argument("path") # adds an argument called path to the parser
    args = parser.parse_args(argv) # parses the argv argument and stores it inside args
    try: # try to run parse_file and totals_by_bin functions
        result = parse_file(args.path) # runs the parse_file function with args.path then stores the result in result
        totals = totals_by_bin(result[0]) # runs the totals_by_bin function on the good list inside result then stores the result inside totals
        totals = sorted(totals.items()) # creates a sorted list of the items inside the totals dictionary with the sorting being the keys A-Z then storing the list inside totals
        for bin_code, total in totals: # loops through the bin_code and total in totals
            print(f"BIN {bin_code}: {total}") # prints f string with bin_code and total
        if len(result[1]) > 0: # checks if the length of the bad list in result is greater than 0
            for count, text in result[1]: # loops through count and text in the bad list inside result
                print(f"line {count}: {text}") # prints f string with count and text
            return 3 # exit code 3 if theres bad lines
        return 0 # exit code 0 if all lines are good lines
    except FileNotFoundError as err: # if FileNotFoundError raises then go here and assign FileNotFoundError as err
        print(f"ERROR: file not found: {args.path}") # prints f string with args.path
        return 1 # exit code 1 if FileNotFoundError

if __name__ == "__main__": # only runs main when this file is run directly
    raise SystemExit(main()) # raises SystemExit with the return code from main

# PREDICTION:
# BIN A-05: 20
# BIN C-20: 30
# line 5: BIN=D-14 SKU=SKU-3301 QTY=ten
# 3 - $LASTEXITCODE

# Real run matched with exitcode 3

