# Run: (no run, written answers only)

# B1. Your test does `output = capsys.readouterr().out`.
#   (a) What text lands in `.out`, and what text lands in `.err`?
#   (b) Why do your CLI tests read `.out` and not `.err`?
#   (c) Your no-arguments test doesn't read either one. How does it check the failure instead?
# ANSWER:
#   (a) prints land in .out while error and usage streams land in .err
#   (b) cli tests read .out since every output is a print rather than an err message
#   (c) first checks the missing argument for the file when running main and raises SystemExit with error code 2. no return is ever reached

# B2. Your code has `def main(argv=None):` and then `args = parser.parse_args(argv)`.
#   (a) What does `parse_args` read when `argv` is `None`?
#   (b) What does it read when a test calls `main(["data/po_lines.txt"])`?
#   (c) Why is a list of strings the right thing for a test to pass?
# ANSWER:
#   (a) parse_args reads the real command line like sys.argv[1:]
#   (b) parse_args will then read the list passed into main which is "data/po_lines.txt"
#   (c) list is the format that is used for sys.argv[1:]

# B3.
#   (a) When the CLI runs with no arguments, what code actually produces exit code 2? What does it print, and to which stream?
#   (b) For a missing file, `main()` does `return 1`. Trace step by step how that 1 becomes the shell's exit code, and name the exact line in the `__main__` block that does it.
# ANSWER:
#   (a) there is no print so it never goes to .out and never goes to .err since we check pytest rasises SystemExit. as soon as main is main([]) the systemexit is raised. 
#   (b) argparse with a missing file will return 1 because it will attempt to check for the file using if not path.exists(). raise SystemExit(main()) will receive the returned 1 then raises SystemExit(1)

# B4.
#   (a) Which tool reads `pythonpath = ["src"]` in `pyproject.toml`?
#   (b) Does `python -m po_recon.cli data/po_lines.txt` read it? Yes or no, and why?
#   (c) Write the exact PowerShell line that fixes it. Why does it only work in that one terminal window?
# ANSWER:
#   (a) pytest
#   (b) no because python only reads whats passed into the command line which doesn't have the pythonpath
#   (c) $env:PYTHONPATH="src" and only works in this terminal window because we run that in the environment for that instance

# B5. Take `sorted(totals.items(), key=lambda pair: (-pair[1], pair[0]))`.
#   (a) What is `pair`, and where does it come from?
#   (b) What does the lambda return for one pair? Write it for `("SKU-1042", 13)`.
#   (c) `sorted()` always goes smallest to largest. So why does the minus sign put the biggest total first?
#   (d) What job does `pair[0]` do?
# ANSWER:
#   (a) pair is the first and second item in the tuple like (sku, qty)
#   (b) lambda will return the first check and then the second check as a tuple so (-13, 'SKU-1042')
#   (c) this reverses the order so a 13 turns into -13 which is smaller. it stays smallest to largest by reversing the signs for the numbers
#   (d) pair[0] calls on the first item of the tuple then sorts the tuples in A-Z order if a tiebreaker is needed, which is only when the qty match for tuples