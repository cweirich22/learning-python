# Run: python drills/argparse_practice.py
import argparse # loads the argparse module

parser = argparse.ArgumentParser(description="PO short report") # creates the parser object; description shows up in the --help text
parser.add_argument("po_file") # declares one required positional argument; its value is saved as args.po_file (always a string)
parser.add_argument("--min-short", type=int, default=1) # declares an optional argument; type=int converts the typed text to an int; default=1 is used if it is left out
parser.add_argument("--verbose", action="store_true") # --verbose: optional flag (the -- makes it optional). action="store_true" takes no value — typed gives True, omitted gives False. Lands on args.verbose.

args = parser.parse_args(["data/po_lines.txt"]) # parses the list instead of the real command line and returns an object holding every argument as an attribute
print(args.po_file) # prints the value that filled the po_file slot , shown as plain text and no quotes
# A1: data/po_lines.txt
print(args.min_short) # with no typed text it uses the default 1 then prints it
# A2: 1
print(args.verbose) # prints False since theres no --verbose
# A3: False

args = parser.parse_args(["data/po_lines.txt", "--min-short", "3", "--verbose"]) # parses the list with the po_file being data/po_lines.txt and the 3 which comes as a string then is converted to an integer being set as an integer with --verbose setting args.verbose to True
print(args.min_short) # prints the min short which is 3
# A4: 3
print(args.min_short + 1) # adds the 1 to min-short then prints the result
# A5: 4
print(args.verbose) # prints the boolean which is True since --verbose argument was an argument
# A6: True

args = parser.parse_args(["--min-short", "5", "other.txt"]) # parses the list with the po_file argument filled with other.txt and min-short being set to 5
print(args.po_file, args.min_short) # prints the new arg with the min short being 5 as in integer
# A7: data/po_lines.txt 5

# CORRECTIONS:
# A7: other.txt 5 - creates a new box with other.txt being the po_file with min-short set to 5
