# Run: python -m pytest drills/quiz_dec12_build -v
import pytest # loads the pytest module
from putaway_totals import main, parse_putaway_line, parse_file, totals_by_bin, PutawayLine # loads main, parse_putaway_line, parse_file, totals_by_bin, and PutawayLine from putaway_totals file

@pytest.mark.parametrize(
    "line, expected", # names of the two values each case provides
    [
        ("BIN=A-05 SKU=SKU-1042 QTY=12", PutawayLine(bin_code='A-05', sku='SKU-1042', qty=12)), # the string will run through parse_putaway_line and return the PutawayLine object with expected values
        ("BIN=C-20 SKU=SKU-2210 QTY=25", PutawayLine(bin_code='C-20', sku='SKU-2210', qty=25)), # the string will run through parse_putaway_line and return the PutawayLine object with expected values
        ("BIN=D-14 SKU=SKU-3301 QTY=ten", None), # the string will run through parse_putaway_line and return the None as expected value
        ("BIN=D-1 SKU=SKU-3301 QTY=3", None) # the string will run through parse_putaway_line and return the None as expected value
    ],
)
def test_parse_putaway_line(line, expected): # pytest calls this once per case
    result = parse_putaway_line(line) # runs parse_putaway_line with line then stores the result in result
    assert result == expected # checks that result is equal to expected for that case

@pytest.mark.parametrize(
    "lines", # name of the value for the case
    [[PutawayLine(bin_code='A-05', sku='SKU-1042', qty=12), PutawayLine(bin_code='C-20', sku='SKU-2210', qty=25), # the PutawayLine objects with the values will run through totals_by_bin function
      PutawayLine(bin_code='A-05', sku='SKU-2210', qty=25)] # the PutawayLine object with the values will run through totals_by_bin function
    ],
)
def test_totals_by_bin(lines): # pytest calls this on the lines case
    result = totals_by_bin(lines) # runs totals_by_bin function on lines then stores the result in result
    assert result == {'A-05': 37, 'C-20': 25} # checks result is equal to the dictionary

def test_no_good_lines_has_no_totals(): # pytest calls this once
    assert totals_by_bin([]) == {} # checks that running totals_by_bin function using an empty list will be equal to an empty dictionary

def test_good_file_returns_0(tmp_path, capsys): # pytest calls this once with tmp_path and capsys
    path = tmp_path / "new_file.txt" # builds a temporary file path and stores it inside path
    path.write_text("BIN=A-05 SKU=SKU-1042 QTY=12\nBIN=C-20 SKU=SKU-2210 QTY=25\n\nBIN=A-05 SKU=SKU-0990 QTY=8\n") # creates the file and writes the string as text in the path file
    result = main([str(path)]) # runs main with the list path as a string then stores the result in result
    assert result == 0 # checks that the result is equal to 0
    out = capsys.readouterr().out # stores the .out output in out
    assert out == "BIN A-05: 20\nBIN C-20: 25\n" # checks that out is equal to the string

def test_real_sample_file_return_and_out(capsys): # pytest calls this once  with capsys
    result = main(["drills/quiz_dec12_build/putaway_sample.txt"]) # runs main with the string in a list as the path then stores the result in result
    assert result == 3 # checks that result is equal to 3
    out = capsys.readouterr().out # stores the .out output in out
    assert "line 5:" in out # checks that the string is in the output

def test_missing_file_returns_1(tmp_path): # pytest calls this once with tmp_path
    path = tmp_path / "nope.txt" # builds a temporary file path and stores it inside path
    result = main([str(path)]) # runs main function with a list of path as a string
    assert result == 1 # checks that the result is equal to 1

def test_no_args(): # pytest calls this once
    with pytest.raises(SystemExit) as exc: # expects SystemExit to be raised, if raised then the exception info is stored inside exc
        main([]) # calls main with an empty list which will raise SystemExit(2)
    assert exc.value.code == 2 # checks that the exception was caught and has exit code 2

# PREDICT which tests fail when changing parse_file start=1 to start=0
# PASS
# PASS
# PASS
# PASS
# PASS
# PASS
# PASS
# FAIL - test_real_sample_file_return_and_out - fails because then checking the out for line 5: will not match the correct output. 
# PASS
# PASS
#

# Every other test passed as they do not check for any enumerate counts, only test_real_sample_file_return_and_out does

