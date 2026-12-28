# Run: pytest drills/quiz_dec19_build/test_shortage_cli.py
import pytest # laods the pytest module
from shortage_cli import main # loads main from shortage_cli module

def test_clean_file(tmp_path, capsys): # pytest calls this once with tmp_path and capsys
    path = tmp_path / "new.txt" # builds a temporary file path and stores it in path
    path.write_text("SKU=SKU-1111 SHORT=5\nSKU=SKU-2222 SHORT=1\nSKU=SKU-1111 SHORT=1\nSKU=SKU-3333 SHORT=6\nSKU=SKU-4444 SHORT=1\n") # creates the file by writing text into the path
    result = main([str(path)]) # runs main with the oath as a string then stores the return in result
    assert result == 0 # checks that result is equal to 0
    out = capsys.readouterr().out # assigns the stdout to out
    assert out == "SHORT SKU-1111: 6\nSHORT SKU-3333: 6\nSHORT SKU-2222: 1\nSHORT SKU-4444: 1\n" # checks that out is equal to the string with new lines

def test_min_short_10(tmp_path, capsys): # pytest calls this once with tmp_path and capsys
    path = tmp_path / "new.txt" # builds a temporary file path and stores it in path
    path.write_text("SKU=SKU-1111 SHORT=50\nSKU=SKU-2222 SHORT=1\nSKU=SKU-1111 SHORT=1\nSKU=SKU-3333 SHORT=21\nSKU=SKU-4444 SHORT=1\n") # creates the file by writing text into the path
    result = main([str(path), "--min-short", "10"]) # runs main with the path, min-short, and the value of min-short then stores the return in result
    assert result == 0 # checks that result is equal to 0
    out = capsys.readouterr().out # assigns the stdout to out
    assert out == "SHORT SKU-1111: 51\nSHORT SKU-3333: 21\n" # checks that out is equal to the string with new lines

def test_min_short_negative_returns_2(tmp_path, capsys): # pytest calls this once with tmp_path and capsys
    path = tmp_path / "new.txt" # builds a temporary file path and stores it in path
    result = main([str(path), "--min-short", "-1"]) # runs main with the srguments then stores the return in result
    assert result == 2 # checks that result is equal to 2
    out = capsys.readouterr().out # assigns the stdout to out
    assert out == "error: --min-short must be >= 0\n" # checks that out is equal to the string

def test_bad_line(tmp_path, capsys): # pytest calls this once with tmp_path and capsys
    path = tmp_path / "new.txt" # builds a temporary file path and stores it in path
    path.write_text("SKU=SKU-1111 SHORT=5\nSKU=SKU-2222 SHORT=1\nSKU= SHORT=1\n") # creates the file by writing text into the path
    result = main([str(path)]) # runs main with the oath as a string then stores the return in result
    assert result == 3 # checks that result is equal to 3
    out = capsys.readouterr().out # assigns the stdout to out
    assert out == "SHORT SKU-1111: 5\nSHORT SKU-2222: 1\nline 3: SKU= SHORT=1\n" # checks that out is equal to the string with new lines

def test_missing_file_returns_1(tmp_path, capsys): # pytest calls this once with tmp_path and capsys
    path = tmp_path / "new.txt" # builds a temporary file path and stores it in path
    result = main([str(path)]) # runs main with the oath as a string then stores the return in result
    assert result == 1 # checks that result is equal to 1
    out = capsys.readouterr().out # assigns the stdout to out
    assert out == f"error: file not found: {path}\n" # checks that out is equal to the f string

def test_no_arguments(): # pytest calls this once 
    with pytest.raises(SystemExit) as exc: # with pytest raising SystemExit as exc
        main([]) # runs main with no arguments
    assert exc.value.code == 2 # checks that exc.value.code is equal to 2