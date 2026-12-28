# Run: python drills/quiz_dec19_build/shortage_cli.py drills/quiz_dec19_build/shortages_sample.txt --min-short 5

import argparse # loads the argparse module
from pathlib import Path # loads Path from the pathlib module

def parse_shortages(path): # creates a function called parse_shortages with a aprameter called path
    totals = {} # stores an empty dictionary inside totals
    bad = [] # stores an empty list inside bad
    with open(path, "r") as f: # opens the path in read mode as f
        for line_num, raw_line in enumerate(f, start=1): # loops through f using enumerate starting as 1 with the count being line_num and raw_line being the actual line
            line = raw_line.strip() # assigns raw_line.strip() to line
            if line != "": # checks if line is not blank
                parts = line.split() # splits line and stores the result in parts
                if len(parts) == 2 and parts[0].startswith("SKU=") and parts[1].startswith("SHORT="): # checks if the length of parts is equal to 2 and each part starts with the string
                    sku = parts[0].split("=", 1)[1] # splits parts[0] by "=" then stores the second index as the sku
                    qty = parts[1].split("=", 1)[1] # splits parts[1] by "=" then stores the second index as the qty
                else: # if any are False then append the line_num and line as a tuple to bad list
                    bad.append((line_num, line)) # appends a tuple of line_num and line to the bad list
                    continue # moves on to the next instance of the loop
                if not sku: # if sku is None
                    bad.append((line_num, line)) # appends the line_num and line as a tuple to the bad list
                    continue # moves on to the next instance of the loop
                try: # try making qty and integer
                    qty = int(qty) # converts qty to an integer and stores it inside qty
                except ValueError: # exception if ValueError is raised
                    bad.append((line_num, line)) # appends the line_num and line as a tuple to the bad list
                    continue # moves on to the next instance of the loop
                if qty < 0: # checks if qty is less than 0
                    bad.append((line_num, line)) # appends the line_num and line as a tuple to the bad list
                    continue # moves on to the next instance of the loop
                if sku not in totals: # checks if sku is not in the totals dictionary
                    totals[sku] = qty # adds sku as a key and qty as the value to the totals dictionary
                else: # if sku is already in totals
                    totals[sku] += qty # adds the qty to the total qty of the sku value
            else: # if the line is blank then continue to the next line
                continue # moves on to the next instance of the loop
    return (totals, bad) # returns the totals dictionary and lad list as a tuple

def rank_shortages(totals, min_qty=1): # creates a function called rank_shortages with two parameters: totals and min_qty with a default value of 1
    shortages = [] # stores an empty list inside shortages
    for sku, qty in totals.items(): # loops through the sku and qty pair inside totals using items()
        if qty >= min_qty: # checks if qty is greater than or equal to min_qty which is 1
            shortages.append((sku, qty)) # appends the sku and qty tuple to the shortages list
    ranked = sorted(shortages, key=lambda pair: (-pair[1], pair[0])) # sorts the shortages list based on qty DESC and the sku tiebreaker from smallest to largest then stores the sorted list inside ranked
    return ranked # returns the ranked list

def main(argv=None): # creates a function called main with a argv=None as a parameter
    parser = argparse.ArgumentParser() # creates an argument parser and assigns it to parser
    parser.add_argument("path") # adds the path argument to the parser
    parser.add_argument("--min-short", type=int, default=1) # adds the min_short argument as an integer with dault value of 1 to the parser
    args = parser.parse_args(argv) # parses the args from argv and stroes them in args
    if args.min_short < 0: # checks if args.min_short is less than 0
        print("error: --min-short must be >= 0") # if True, prints the error message
        return 2 # returns 2
    path = Path(args.path) # converts args.path into a path and stores it in path
    if not path.exists(): # check if path exists
        print("error: file not found:", path) # if path doesn't exist then print the error with path
        return 1 # returns 1
    totals, bad = parse_shortages(path) # runs parse_shortages on path then separates the result with the first item being totals and the second item being bad
    ranked = rank_shortages(totals, min_qty=args.min_short) # runs rank_shortages on totals with the min_qty being equal to the args.min_qty then stores the result in ranked
    for sku, qty in ranked: # loops through the sku and qty in ranked
        print(f"SHORT {sku}: {qty}") # prints the string with sku and qty for each line
    for line_num, text in bad: # loops through the line_num and text in bad
        print(f"line {line_num}: {text}") # prints the string with line_num and text
    if bad: # if Bad is not empty
        return 3 # returns 3
    return 0 # returns 0

if __name__ == "__main__": # only runs main directly
    raise SystemExit(main()) # raises SystemExit with the exit code being the return of main