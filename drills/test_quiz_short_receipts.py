# Run: python -m pytest drills/test_quiz_short_receipts.py -v
import subprocess # loads the subprocess module
import sys # loads the sys module

def test_no_args_exits_2(): # running with no args should be a usage error
    r = subprocess.run([sys.executable, "drills/quiz_short_receipts.py"], capture_output=True, text=True) # run the CLI with no extra args
    assert r.returncode == 2 # usage error code

def test_missing_file_exits_1(): # running with a missing file should be a filenotfound error
    r = subprocess.run([sys.executable, "drills/quiz_short_receipts.py", "drills/nope.csv"], capture_output=True, text=True) # running the CLI with a missing file
    assert r.returncode == 1 # filenotfound error code

def test_short_lines_exits_3(tmp_path): # running with short lines should exit with 3
    csv_path = tmp_path / "receipts.csv" # joins an empty temporary folder pytest creates with the name of the csv file added to the end
    csv_path.write_text("po,sku,ordered,received\nPO-1,SKU-1,10,7\nPO-2,SKU-2,5,5\n") # creates then writes to the csv_path the header and two rows of values which contain the po, sku, ordered, and received
    r = subprocess.run([sys.executable, "drills/quiz_short_receipts.py", str(csv_path)], capture_output=True, text=True) # runs the CLI with the newly created csv file
    assert "short by" in r.stdout # checks to see if r.stdout has "short by"
    assert "1 of 2 lines short." in r.stdout # checks to see if r.stdout has "1 of 2 lines short."
    assert r.returncode == 3 # has short lines error code

# PREDICTIONS:
# test_no_args_exits_2: PASS
# test_missing_file_exits_1: PASS
# test_short_lines_exits_3: PASS

