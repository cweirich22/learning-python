# Run: (no run, written answers only)

# B1. Your test does `output = capsys.readouterr().out`.
#   (a) What text lands in `.out`, and what text lands in `.err`?
#   (b) Why do your CLI tests read `.out` and not `.err`?
#   (c) Your no-arguments test doesn't read either one. How does it check the failure instead?
# ANSWER:
#   (a) standard print lines are landed in .out while error messages lands in .err
#   (b) the summary is all printed to .out rather than .err
#   (c) checks based on if the argument exists and then has a return code, then that return code is checked with systemexit

# B2. Your code has `def main(argv=None):` and then `args = parser.parse_args(argv)`.
#   (a) What does `parse_args` read when `argv` is `None`?
#   (b) What does it read when a test calls `main(["data/po_lines.txt"])`?
#   (c) Why is a list of strings the right thing for a test to pass?
# ANSWER:
#   (a) reads the command line
#   (b) reads the list passed into main
#   (c) thats the format that is already uses, a list of strings

# B3.
#   (a) When the CLI runs with no arguments, what code actually produces exit code 2? What does it print, and to which stream?
#   (b) For a missing file, `main()` does `return 1`. Trace step by step how that 1 becomes the shell's exit code, and name the exact line in the `__main__` block that does it.
# ANSWER:
#   (a) raise SystemExit(main())
#   (b) when the code checks if the path exists, it prints an f string with the path which goes to .out then returns 1

# B4.
#   (a) Which tool reads `pythonpath = ["src"]` in `pyproject.toml`?
#   (b) Does `python -m po_recon.cli data/po_lines.txt` read it? Yes or no, and why?
#   (c) Write the exact PowerShell line that fixes it. Why does it only work in that one terminal window?
# ANSWER:
#   (a) pytest
#   (b) no because only pytest will know the pythonpath from pyproject.toml. Plain python will not automatically know the path
#   (c) $env:PYTHONPATH = "src" - because we are putting it into that environment only 

# B5. Take `sorted(totals.items(), key=lambda pair: (-pair[1], pair[0]))`.
#   (a) What is `pair`, and where does it come from?
#   (b) What does the lambda return for one pair? Write it for `("SKU-1042", 13)`.
#   (c) `sorted()` always goes smallest to largest. So why does the minus sign put the biggest total first?
#   (d) What job does `pair[0]` do?
# ANSWER:
#   (a) pair is how we address the position to sort and how we want to sort it, it comes from the key and value pair in the dictionary
#   (b) the lambda returns (13, 'SKU-1042')
#   (c) this negates smallest to largest and flips the order to largest to smallest
#   (d) this tells the position of the pair to sort which is the first item in the pair

# SCORE: 2/5