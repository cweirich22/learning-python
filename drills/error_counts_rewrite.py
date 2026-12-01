# Run: python drills/error_counts_rewrite.py
import re # loads the re module

with open("drills/scanner.log", "r") as f: # opens the scanner.log file in read mode as f
    ERROR_RE = r"(SCN-\d+) ERROR (\w+)" # creates a regex pattern with two capture groups meant to get the scanner and Error type
    scanner_counts = {} # creates an empty disctionary then assigns it to scanner_counts
    desc_counts = {} # creates an empty dictionary then assigns it to desc_counts
    for line in f: # loops through each line in f
        scanner = re.search(ERROR_RE, line) # runs the regex pattern ERROR_RE on the line then assigns the result to scanner
        if scanner is None: # checks if scanner result is None
            continue # if True then continue to the next line in the loop
        scanner_counts[scanner.group(1)] = scanner_counts.get(scanner.group(1), 0) + 1 # creates a key value pair of the scanner as long as it doesn't exist. the first add sets the deault value to 0 then adds one. if the key already exists then just add one
        desc_counts[scanner.group(2)] = desc_counts.get(scanner.group(2), 0) + 1 # creates a key value pair of the error type as long as it doesn't exist. the first add sets the deault value to 0 then adds one. if the key already exists then just add one

print(scanner_counts, desc_counts) # print both disctionaries on one line