# Run: python drills/quiz_dec19_retake1.py data/picks.txt A-14
import sys
import re
import sqlite3
import argparse
import subprocess

print(sys.argv[1])
# Q1: data/picks.txt

parser = argparse.ArgumentParser()
parser.add_argument("source")
parser.add_argument("--min-qty", type=int, default=2)
args = parser.parse_args(["data/orders.txt", "--min-qty", "8"])
print(args)
# Q2: Namespace(source='data/orders.txt', min-qty=8)
print(type(args).__name__)
# Q3: Namespace
args_default = parser.parse_args(["data/orders.txt"])
print(args_default)
# Q4: Namespace(source='data/orders.txt', min-qty=2)

backorders = {"SKU-7001": 3, "SKU-2040": 11, "SKU-0915": 11}
rank_key = lambda item: (-item[1], item[0])
print(rank_key(("SKU-3300", 7)))
# Q5: (-7, 'SKU-3300')
print(sorted(backorders.items(), key=rank_key))
# Q6: [('SKU-0915', 11), ('SKU-2040', 11), ('SKU-7001', 3)]

def label_pallet(zone, count):
    return f"ZONE {zone} ({count})"

label_pallet("B-02", 6)
# Q7: Nothing
print(label_pallet("B-02", 6))
# Q8: ZONE B-02: (6)

print(list(enumerate(["BIN-1", "BIN-2", "BIN-3"], start=1)))
# Q9: [(1, 'BIN-1'), (2, 'BIN-2'), (3, 'BIN-3')]

m1 = re.search(r"LOT-(\d+)", "pallet LOT-4091 ready")
print(m1.group(0))
# Q10: LOT-4091
print(m1.groups())
# Q11: ('4091',)

m2 = re.search(r"([A-Z]+)-(\d+)", "rack DOCK-18 clear")
print(m2.groups())
# Q12: ('DOCK', '18')

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE items (sku TEXT PRIMARY KEY, aisle TEXT)")
cur.execute("CREATE TABLE picks (pick_id INTEGER, sku TEXT, qty INTEGER)")
cur.executemany(
    "INSERT INTO items VALUES (?, ?)",
    [
        ("SKU-100", "A1"),
        ("SKU-200", "B2"),
        ("SKU-300", "C3"),
    ],
)
cur.executemany(
    "INSERT INTO picks VALUES (?, ?, ?)",
    [
        (1, "SKU-200", 10),
        (2, "SKU-100", 25),
        (3, "SKU-200", 15),
        (4, "SKU-100", 5),
    ],
)

print(
    cur.execute(
        """
        SELECT p.pick_id, p.sku, i.aisle, p.qty
        FROM picks AS p
        INNER JOIN items AS i ON p.sku = i.sku
        WHERE p.qty >= ?
        ORDER BY p.pick_id
        """,
        (10,),
    ).fetchall()
)
# Q13: [(1, 'SKU-200', 'B2', 10), (2, 'SKU-100', 'A1', 25), (3, 'SKU-200', 'B2', 15)]

print(
    cur.execute(
        """
        SELECT sku, SUM(qty)
        FROM picks
        GROUP BY sku
        ORDER BY SUM(qty) DESC, sku ASC
        """
    ).fetchall()
)
# Q14: [('SKU-100', 30), ('SKU-200', 25)]

print(
    cur.execute(
        """
        SELECT i.sku
        FROM items AS i
        INNER JOIN picks AS p ON p.sku = i.sku
        WHERE i.sku = ?
        """,
        ("SKU-300",),
    ).fetchall()
)
# Q15: []

conn.close()

try:
    subprocess.run(
        [sys.executable, "-c", "import sys; sys.exit(3)"],
        check=True,
    )
    print("done")
except subprocess.CalledProcessError as e:
    print(f"failed:{e.returncode}")
# Q16: failed:3


# CORRECTIONS:
# Q2: Namespace(source='data/orders.txt', min_qty=8) - argparse automatically converts hyphens in CLI flags to underscores
# Q4: Namespace(source='data/orders.txt', min_qty=2) - argparse automatically converts hyphens in CLI flags to underscores
# Q8: ZONE B-02 (6) - There was no colon