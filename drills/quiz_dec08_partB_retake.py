# Run: (no run, written answers only)
# B1: Why does `import po_recon` work under pytest but fail with plain `python -m po_recon.cli`, and what fixes it in PowerShell?
# pytest will go through each folder and subfolders in the directory while the plain one will not. to fix in the powershell you can assign a pythonpath = ["src"]
# B2: What exactly is capsys.readouterr().out, and why do the tests use `in` instead of `==`?
# capsys.readouterr().out is the output of the script and we use in instead of equals because the output may have more than just the string while == looks for a fullmatch
# B3: Give the two reasons parse_file RETURNS (good, bad) instead of printing them. Which one matters most for this project?
# this allows us to work with both good and bad easily in functions and run tests on them. if not returned then we will not be able to run tests on the good and bad lists unless parametrizing them
# B4: What does parser.parse_args(argv) read when argv is None, and what does it read when a test passes ["po.txt"]? Why does that matter?
# reads there is no path argument and when putting po.txt this fills in the path argument
# B5: Why does main([]) need pytest.raises(SystemExit) with .code == 2, while the missing-file case can just assert main([...]) == 1?
# not sure

# CORRECTIONS:
# B1: The reason is wrong. pytest doesn't search subfolders. It reads the `pythonpath = ["src"]` setting in `pyproject.toml`, and plain `python` never reads that file. Your fix is also
#     in pyproject syntax, not PowerShell. The PowerShell fix is `$env:PYTHONPATH = "src"`, which tells this terminal session to look inside `src` for imports.
# B4: `parse_args(None)` doesn't mean "no path." It means "go read the real command line," which is `sys.argv[1:]`, whatever you typed after the script name. When a test passes `["po.txt"]`, 
#     argparse uses that list **instead of** the command line. That matters because tests can feed `main()` fake arguments without ever typing a command.
# B5: The model goes like this. `return 1` is **your code** deciding to hand back a 1, so `main([...]) == 1` can check it like any other return value. But with `main([])`, argparse sees the 
#     required `path` is missing, prints an error, and **raises `SystemExit(2)` itself**. `main` never reaches a `return`, so there's no value to compare. A raised exception has to be caught, 
#     which is why you need `with pytest.raises(SystemExit) as exc:` and then `exc.value.code == 2`.