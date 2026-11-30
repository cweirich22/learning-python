# Run: python drills/quiz_nov28.py SKU-3301 12
import re # loads the re module
import sqlite3 # loads the sql module
import subprocess # loads the subprocess module
import sys # loads the sys module

print(len(sys.argv)) # pritns the length of the script plus any number of arguments                    
# A1: 3
print(sys.argv[1]) # prints the first argument       
# A2: SKU-3301
print(sys.argv[2] * 2) # repeats the second argument (the string '12') twice            
# A3: 1212

m = re.search(r"BIN-(\w+)", "scan BIN-C2 ok") # searches the string for the pattern; m is a match object, or None if nothing matched
print(m.groups()) # creates a tuple which includes all the capture groups stored in m
# A4: [('C2',)]
print(m.group(1)) # prints out the string of first capture group
# A5: 'C2'

conn = sqlite3.connect(":memory:") # opens a database only using RAM
cur = conn.cursor() # the cursor sends SQL and holds the result
cur.execute("CREATE TABLE inventory (sku TEXT, bin TEXT, on_hand INTEGER)") # creates a table called inventory with the following columns and formats: sku TEXT, bin TEXT, on_hand INTEGER
rows = [("SKU-3301", "A1", 4), ("SKU-3302", "B2", 15), ("SKU-3303", "A1", 0), ("SKU-3304", "C3", 9)] # creates a list of tuples and assigns them to rows
cur.executemany("INSERT INTO inventory VALUES (?, ?, ?)", rows) # inserts values into the inventory table using rows 
conn.commit() # save the inserts

cur.execute("SELECT sku FROM inventory WHERE on_hand < 10 ORDER BY on_hand") # pulls the sku from inventory based on each row where the on_hand is less than 10 then order the skus based on smallest on_hand to largest
print(cur.fetchall()) # creates a list of tuples which includes all skus that matches 
# A6: [('SKU-3303',), ('SKU-3301',), ('SKU-3304',)]

cur.execute("SELECT COUNT(*) FROM inventory WHERE bin = ?", ("A1",)) # counts the rows where the bin was equal to "A1"
print(cur.fetchone()) # puts the count into a tuple
# A7: 2

cur.execute("SELECT COUNT(*) FROM inventory WHERE bin = ?", ("Z9",)) # puts the count of all the rows where the bin consists of the string
print(cur.fetchone()[0]) # prints the first index of the tuple
# A8: 0

cur.execute("SELECT sku, on_hand FROM inventory ORDER BY on_hand DESC") # selects the sku and on_hand from inventory in descending order
print(cur.fetchone()) # prints the first tuple
# A9: ('SKU-3302' , 15)


def check_qty(qty): # creates a function called check_qty with a parameter called qty
    try: # check if qty is less than 0 and if it is then raise ValueError, else return the qty times 2
        if qty < 0: # check if qty is less than 0
            raise ValueError("negative qty") # if True then raise ValueError("negative qty")
        return qty * 2 # if False, return qty times 2
    except ValueError: # if ValueError is raised then return bad
        return "bad" # return bad


print(check_qty(6)) # print the result of the funciton with the qty
# A10: 12
print(check_qty(-3)) # print the result of the function with the qty
# A11: bad


def log_short(ordered, received): # creates a function called log_short with two parameters called ordered and received
    print(ordered - received) # print the result of ordered minus received


result = log_short(10, 7) # runs the function with the two parameters then stores the result in result
print(result) # prints None since there was no return in the function
# A12 (two lines total from these two statements):
# 3
# None

counts = {"jam": 3, "misread": 5, "timeout": 3, "low_battery": 1} # creates a dicitonary called counts
ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])) # sorts the counts dictionary based on the values and keys for tiebreakers
print(ranked[:2]) # prints the list of tuples sorted highest count first, with the keys alphabetical order breaking ties
# A13: {'low_battery': 1, 'jam': 3}

print(sorted(["10", "9", "100"])) # prints the sorted list with each string sorted alphabetically, character by character
# A14: ['9', '10', '100']

r = subprocess.run([sys.executable, "-c", "import sys; sys.exit(3)"]) # starts a separate program and runs on the same python as this file then stops the progrm with exit code 3
print(r.returncode) # prints the returncode of r
# A15: crashes since theres no check=True which is a CalledProcessError

try: # try to run the separate program and stop it with exit code 3, if successful then print ran clean, iif CalledProcessError then assign it to e and print the string with the returncode for e
    subprocess.run([sys.executable, "-c", "import sys; sys.exit(3)"], check=True) # runs a separate program with the current python of this file then stop with exit code 3
    print("ran clean") # prints ran clean if there is no CalledProcessError
except subprocess.CalledProcessError as e: # if CalledProcessError was raised we will assign that to e
    print("failed with", e.returncode) # if True then print the string along with the returncode for e
# A16: failed with 3

# PART A CORRECTIONS:
# A4: ('C2',) - groups() give back a tuple, not a list holding a tuple
# A5: C2 - print on a plain string never shows quotes
# A7: (2,) - fetchone() alwaysa gives back a row tuple, even for COUNT. That's why A8 needs the [0]
# A13: [('misread', 5), ('jam', 3)] - the minus sign puts the highest count first, and the result is a list of tuples, not a dict
# A14: ['10', '100', '9'] - as a string the 1 is before the 9, just a mix up
# A15: 3 - without check=True nothing crashes. python jsut stores the exit code in r.returncode


# PART B:
# What `m.groups()` gives back when the pattern has exactly ONE group.
# Answer: Gives back a 1-item tuple in brackets

# What `fetchall()` gives back when you SELECT one column.
# Answer: A list of 1-item tuples

# What `fetchone()` gives back for `SELECT COUNT(*)`, and how you get the bare number.
# Answer: string of the number which needs to be converted to an integer

# How you write a 1-item tuple for a SQL `?` placeholder.
# Answer: (?,)

# The difference between `return` and `print` inside a function.
# Answer: print will print inside the function while return will return the result which can be stored

# What exit codes 0, 1, 2, and 3 mean in YOUR CLIs.
# Answer:  0 = success, 1 = filenotfound, 2 = invalid usage, 3 = bad lines

# PART B CORRECTIONS: 
# What `m.groups()` gives back when the pattern has exactly ONE group.
# ANSWER: 1-item tuple with no brackets

# What `fetchone()` gives back for `SELECT COUNT(*)`, and how you get the bare number.
# ANSWER: 1-item tuple with the bare number coming from the index like [0]

# How you write a 1-item tuple for a SQL `?` placeholder.
# ANSWER: the comma goes in the values you pass, like ("A1",). the ? lives in the SQL string


# PART C:
# Why does `fetchone()` on `SELECT COUNT(*)` give back a tuple and not a number? What does `[0]` do to it?
# Answer: Fetch will always bring back a tuple since the data that it's pulling from is part of a tuple. Using index 0 will pull the first item and print it alone

# Why does `("A1",)` need the comma? What would `("A1")` actually be, and what would sqlite3 do with it?
# Answer: This would be an ordinary string and will cause a error with incorrect formatting

# In A12, what did `log_short` return, and why? How would you change it so `result` holds the shortage?
# Answer: log_short didn't have a return so it would be None but it does have a print so when running the function it will print without storing the result. Instead we can return ordered - received inside the function while removing the print

# Why do your CLIs use different exit codes (0, 1, 2, 3) instead of always exiting 0? What exit code does Python give when an exception is NOT caught?
# Answer: This will tell us what is excatly wrong with the data which makes it far easier to debug. If not a success and no exit codes are raised, it will always push exit code 1

# In your CLI tests, what does `tmp_path` give you, and why do the tests use `subprocess.run` instead of just calling `main()`?
# Answer: tmp_path fills in the path that this file is currently in. subprocess will create a child to run which will close out of itself once finished

# In `check_qty(-3)`, the text "negative qty" never shows up anywhere. Explain exactly why.
# Answer: we returned the string rather than the ValueError

# PART C CORRECTIONS:
# 1. every row that comes back from SQL is a tuple of columns, even a row with just one column
# 2. sqlite3 will treat the string as a sequence of two characters 'A' and '1', and raise an error saying the wrong number of bindings were supplied (1 needed, 2 given)
# 5. tmp_path is a brand new empty temporary folder that pytest makes for each test, not the folder your file is in. Taht way the tests can write throwaway CSVs without touching your real files. subprocess runs the CLI exactly the way you would from Powershell, so the test can check the real exit code and printed output. Calling main() directly would skip that, and sys.exit would interupt the test
# 6. The raise ValueError("negative qty") does happen but except ValueError catches it right away and returns "bad" instead. The message is attached to the error object, and nothing ever prints it. If you wanted to see it, you'd write except ValueError as e: return str(e)