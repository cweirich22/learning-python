# Run: (no run, written answers only)

# B1. Your test does `output = capsys.readouterr().out`.
#   (a) What text lands in `.out`, and what text lands in `.err`?
#   (b) Why do your CLI tests read `.out` and not `.err`?
#   (c) Your no-arguments test doesn't read either one. How does it check the failure instead?
# ANSWER:
#   (a) the standard output lands in .out and the error output lands in .err.
#   (b) print statements are made to explain the errors so they are output to .out
#   (c) checks the number of arguments right away and if it doesn't match then it systemexits
# CORRECTIONS:
# (b) is too vague and only half right. Your tests read `.out` because `main()` 
# uses `print()` for everything it reports: the summary line, the bad lines, and the missing-file error. `print()` writes to standard output, so all of 
# that text lands in `.out`. (c) describes what argparse does, not how the test checks it. Your test wraps `main([])` in `with pytest.raises(SystemExit) 
# as excinfo:` and then checks `excinfo.value.code == 2`

# B2. Your code has `def main(argv=None):` and then `args = parser.parse_args(argv)`.
#   (a) What does `parse_args` read when `argv` is `None`?
#   (b) What does it read when a test calls `main(["data/po_lines.txt"])`?
#   (c) Why is a list of strings the right thing for a test to pass?
# ANSWER:
#   (a) reads the command line for the arguments
#   (b) reads the argument put into main ratehr than the command line
#   (c) this splits the arguments up rather than having them as one string which doesn't allow for reading multiple arguments without splitting them
# CORRECTIONS:
# (c) is wrong. The list doesn't split anything. The command line already arrives as a list of strings, one per argument, so a 
# test passes that same shape. That lets the test control exactly what `main` sees without anyone typing in a terminal.

# B3.
#   (a) When the CLI runs with no arguments, what code actually produces exit code 2? What does it print, and to which stream?
#   (b) For a missing file, `main()` does `return 1`. Trace step by step how that 1 becomes the shell's exit code, and name the exact line in the `__main__` block that does it.
# ANSWER:
#   (a) prints to .out and is an invalid usage
#   (b) when running with open this checks if the file exists and if it doesnt then it raises FileNotFoundError which we then use return 1. the line is raise SystemExit(main())
# CORRECTIONS:
# - (a) never names what produces the 2, and the stream is wrong. **argparse itself** sees that the required `path` is missing, prints the usage error to 
# **stderr**, and exits with 2 from inside `parse_args()`. Your code never writes `return 2`, and that text does not go to `.out`. (b) names the right 
# line, `raise SystemExit(main())`, but the trace is wrong for `cli.py`. Your `cli.py` doesn't raise `FileNotFoundError`. It checks `if not path.exists():` 
# and then does `return 1`. The `try/except FileNotFoundError` is in your putaway script. The missing step is this: `main()` hands 1 back to 
# `raise SystemExit(main())`, and `SystemExit` ends the program with that number as the exit code.

# B4.
#   (a) Which tool reads `pythonpath = ["src"]` in `pyproject.toml`?
#   (b) Does `python -m po_recon.cli data/po_lines.txt` read it? Yes or no, and why?
#   (c) Write the exact PowerShell line that fixes it. Why does it only work in that one terminal window?
# ANSWER:
#   (a) pytest
#   (b) no because po_recon is inside src
#   (c) $ENV:PYTHONPATH="src"
# CORRECTIONS:
# (a) pytest is right, and (b) "no" is right. The reason in (b) is off, though. `python -m` doesn't read it because `pythonpath = ["src"]` is a **pytest** 
# setting, and plain Python never reads `pyproject.toml`. (c) has the right line, `$env:PYTHONPATH = "src"`, but you skipped why it only works in that one 
# window. It's an environment variable for that one terminal session, so a new window starts without it.

# B5. Take `sorted(totals.items(), key=lambda pair: (-pair[1], pair[0]))`.
#   (a) What is `pair`, and where does it come from?
#   (b) What does the lambda return for one pair? Write it for `("SKU-1042", 13)`.
#   (c) `sorted()` always goes smallest to largest. So why does the minus sign put the biggest total first?
#   (d) What job does `pair[0]` do?
# ANSWER:
#   (a) pair is the item in the tuple with pair[1] being the second item and pair[0] being the first item of the tuple
#   (b) not sure, still confused on why we use lambda. provide some examples
#   (c) reverses the order to descending from ascending, look at it as an inverse to the order
#   (d) pair[0] will sort smallest to largest based on the first item in the tuple
# CORRECTIONS:
# (a) gets `pair` wrong. `pair` isn't an item inside the tuple. `pair` **is** one whole `(sku, total)` tuple that comes from `totals.items()`, and the 
# lambda runs once for each of those tuples. (b) is blank because you said you're not sure, and a blank part fails the question. (c) says it reverses the 
# order, which is the right idea, but not why. `sorted()` always goes smallest to largest, and the minus sign turns a big total into a very negative 
# number, which counts as small, so the biggest total ends up first. (d) misses that `pair[0]` is the **tiebreaker**. It only matters when two totals are 
# equal, and then it orders those SKUs A–Z.