# Run: python drills/main_argv_demo.py data.txt
# Demo of the main(argv=None) pattern: the same function works from the terminal and from a test.

import argparse  # standard-library module that reads command-line arguments for us


def main(argv=None):  # argv=None means "use the real command line"; a test passes a list instead
    parser = argparse.ArgumentParser(description="Count lines in a file")  # build the parser with a help description
    parser.add_argument("path")  # one required positional argument named path
    args = parser.parse_args(argv)  # argv None -> reads sys.argv[1:]; argv list -> reads that list; missing path -> SystemExit(2)
    print(f"path is {args.path}")  # the value lives on args as an attribute, as a string
    return 0  # return the exit code instead of exiting, so a test can assert on it


if __name__ == "__main__":  # only true when this file is run directly, not when a test imports it
    raise SystemExit(main())  # run main and turn its return value into the process exit code