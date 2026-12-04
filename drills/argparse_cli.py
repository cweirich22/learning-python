# Run (3 times; predict before each one, then check the exit code with: echo $LASTEXITCODE):
#   python drills/argparse_cli.py data/po_lines.txt --min-short 2
#   python drills/argparse_cli.py
#   python drills/argparse_cli.py data/po_lines.txt --min-short two
import argparse # loads the argparse module


def main(): # creates a function called main
    parser = argparse.ArgumentParser(description="PO short report") # creates the parser object; description shows up in the --help text
    parser.add_argument("po_file") # declares one required positional argument; its value is saved as args.po_file (always a string)
    parser.add_argument("--min-short", type=int, default=1) # declares an optional argument; type=int converts the typed text to an int; deafult=1 is used if it is left out
    args = parser.parse_args() # uses the args provided when running the file in the terminal; if the input is bad then argparse stops and prints the usage line plus the error to stderr
    print(f"file={args.po_file} min_short={args.min_short}") # prints f string with the args.po_file and the min-short integer
    return 0 # hands 0 back to SystemExit


if __name__ == "__main__": # runs only when the file is run directly, not when its imported
    raise SystemExit(main()) # calls main then ends the program with main's return value as the exit code

# C1 (run 1: output + exit code):
# file=data/po_lines.txt min_short=2
# 0
# C2 (run 2: output + exit code):
# Error missing positional argument
# 1
# C3 (run 3: output + exit code):
# Error can't convert two to an integer
# 1

# CORRECTIONS:
#   python drills/argparse_cli.py
# usage: argparse_cli.py [-h] [--min-short MIN_SHORT] po_file
# argparse_cli.py: error: the following arguments are required: po_file
# 2
#   python drills/argparse_cli.py data/po_lines.txt --min-short two
# usage: argparse_cli.py [-h] [--min-short MIN_SHORT] po_file
# argparse_cli.py: error: argument --min-short: invalid int value: 'two'
# 2

# argparse always exits with 2 on a usage error