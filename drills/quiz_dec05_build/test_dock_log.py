# Run: python -m pytest drills/quiz_dec05_build -v
import pytest # loads the pytest module
from dock_log import DockReceipt, parse_dock_line, totals_by_dock, main # loads DockReceipt, parse_dock_line, totals_by_dock, main from dock_log


@pytest.mark.parametrize( # runs the test below it once per case in the list, feeding each case into the named parameters
    "line, expected", # names of the values the cases provides
    [
        ("DOCK-15,SKU-1111,QTY=3", DockReceipt(dock=15, sku='1111', qty=3)), # the string will run through parse_dock_line function and return the DockReceipt with all the values, expected is a match of the return of parse_dock_line
        ("DOCK-12,SKU-1111,QTY=22", DockReceipt(dock=12, sku='1111', qty=22)) # the string will run through parse_dock_line function and return the DockReceipt with all the values, expected is a match of the return of parse_dock_line
    ],
)

def test_parse_dock_line(line, expected): # pytest calls this once per case
    result = parse_dock_line(line) # assigns the result of running the line through parse_dock_line function to result
    assert result == expected # checks that the result is equal to expected

@pytest.mark.parametrize( # runs the test below it once per case in the list, feeding each case into the named parameters
    "line", # name of the value the cases provides
    [
        ("DOCK-,SKU-1111,QTY=5"), # the string will run through parse_dock_line and raise a ValueError
        ("DOCK-15,SKU-114,QTY=5") # the string will run through parse_dock_line and raise a ValueError
    ],
)

def test_parse_dock_line_bad_lines(line): # pytest calls this once per case
    with pytest.raises(ValueError): # opens a block and checks that it raises ValueError
        parse_dock_line(line) # bad line is run through parse_dock_line to raise ValueError

def test_totals_by_dock(): # pytest runs this once
    lines = [DockReceipt(dock=15, sku='1111', qty=3), # creates a list of DockReceipts with all the values
             DockReceipt(dock=15, sku='1111', qty=1),
             DockReceipt(dock=12, sku='1111', qty=22),
             DockReceipt(dock=12, sku='1111', qty=4)]
    assert totals_by_dock(lines) == {15: 4, 12: 26} # checks that the list ran in totals_by_dock is equal to the dictionary

def test_tmppath_returns_0(tmp_path, capsys): # pytest runs this once
    path = tmp_path / "dock_temp.txt" # creates a temporary file path 
    path.write_text("DOCK-15,SKU-1111,QTY=3\nDOCK-15,SKU-1111,QTY=1\nDOCK-12,SKU-1111,QTY=22\n") # writes the string to the temporary file which creates it
    result = main([str(path)]) # converts the Path object to a string because argv is a list of strings like a real command line, runs main with it, and stores the exit code in result
    assert result == 0 # checks that result is equal to 0
    out, err = capsys.readouterr() # reads everything printed during the test and unpacks it into out (normal print output) and err (error output)
    assert "DOCK 15: 4" in out # checks that the string is in out
    assert "DOCK 12: 22" in out # checks that the string is in out

def test_bad_lines_returns_3(tmp_path, capsys): # pytest runs this once
    path = tmp_path / "dock_test.txt" # creates a temporary file path 
    path.write_text("DOCK-,SKU-1111,QTY=1\nDOCK-15,SKU-1111,QTY=3\nDOCK-15,SKU-1111,QTY=1\nDOCK-12,SKU-1111,QTY=22\n") # writes the string to the temporary file which creates it
    result = main([str(path)]) # converts the Path object to a string because argv is a list of strings like a real command line, runs main with it, and stores the exit code in result
    assert result == 3 # checks that the result is equal to 3
    out, err = capsys.readouterr() # reads everything printed during the test and unpacks it into out (normal print output) and err (error output)
    assert "line 1: DOCK-,SKU-1111,QTY=1" in out # checks that the string is in out

def test_missing_file_and_no_args(tmp_path): # pytest runs this once
    path = tmp_path / "nope.txt" # joins the file name onto tmp_path, a fresh empty temporary folder pytest gives each test; the file is never created, which makes this the missing-file case
    result = main([str(path)]) # converts the Path object to a string because argv is a list of strings like a real command line, runs main with it, and stores the exit code in result
    assert result == 1 # checks that the result is equal to 1
    with pytest.raises(SystemExit) as exc: # opens a block and checks that it raises SystemExit as exc
        main([]) # runs main with an empty list so argparse finds the required path missing and raises SystemExit(2)
    assert exc.value.code == 2 # exc.value is the SystemExit that got caught, and .code is its exit code; checks that it equals 2

# PREDICTION:
# Break the dock_log.py by changing return 3 to return 0 then predict the tests output:
# PASS
# PASS
# PASS
# PASS
# PASS
# PASS
# FAIL
# PASS