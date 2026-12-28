# Closed-Book Quiz Part B — Explain in Your Own Words (pass = 4/5)
# Answer every lettered part in plain English below each prompt.

# B1. (Friday's miss)
#   (a) When your CLI runs with no arguments, what code actually produces exit code 2? What does it print, and to which stream (.out or .err)?
# argparse raises SystemExit(2) which doesnt print to either stdout or stderr
#   (b) For a missing file (`python -m po_recon.cli missing.txt`), does argparse fail or succeed? Trace step by step how exit code 1 gets back to PowerShell, naming the exact line in the `if __name__ == "__main__":` block.
# argparse succeeds since it doesn't check if a file exists. the error comes in main() when running if not path.exists()
#   (c) Name two OTHER CLI inputs (besides no arguments) that make argparse raise SystemExit(2).
# wrong type like expecting a integer but using a string or an unknown flag

# B2. SQL INNER JOIN vs GROUP BY and execution order
#   (a) Why did `INNER JOIN` keep all 4 receipt rows even when two receipts shared SKU-1042, while `GROUP BY sku` returned only 2 rows?
# Inner join only joins two tables together with matching columns while GROUP BY sku will combine the data so this only output two rows
#   (b) Why did SKU-3099 disappear from the `INNER JOIN` query?
# because it was exclusive to only one table which there needed to be a match to be in the output
#   (c) In SQL's execution order, does `WHERE r.qty >= 15` run BEFORE or AFTER `GROUP BY`? What changes because of that?
# this runs before GROUP BY so the individuals rows in the table must be greater than or equal to 15

# B3. pytest CLI testing
#   (a) In a pytest test for `main([])`, write the exact two-line pattern used to assert that argparse exited with code 2.
# with pytest.raises(SystemExit) as excinfo:
#     main([])
# assert excinfo.value.code == 2
#   (b) Why must tests pass `main(["data/po.txt"])` (a list of strings) instead of `main("data/po.txt")` or `main(Path("data/po.txt"))`?
# this is the way python reads the command lind, as a list of arguments or else it will read each individual character

# B4. Shapes and types
#   (a) What exact Python type and shape does `re.search(r"SKU-(\d+)", "SKU-0812").groups()` return?
# a 1-item tuple 
#   (b) What exact Python type and shape does `cur.execute("SELECT sku FROM skus").fetchall()` return?
# a list of 1-item tuples with the item being the sku
#   (c) What exact Python type and shape does `cur.execute("SELECT COUNT(*) FROM skus").fetchone()` return?
# a 1-item tuple with the item being the total count

# B5. raise vs return vs print
#   (a) If a function runs `raise ValueError("bad qty")` and nothing catches it, does `raise` itself print anything, and what exit code does Python return to the shell?
# nothing is printed and the ValueError goes to stderr.the exit code is 1
#   (b) If `format_bin("A-05", 12)` returns `"BIN A-05: 12"` and the caller writes `format_bin("A-05", 12)` with no `print(...)`, what appears on screen and why?
# nothing appears on the screen since you need a print for there to be anything in stdout

# SCORE: 4/5