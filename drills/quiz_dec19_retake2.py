# Run: python drills/quiz_dec19_retake2.py data/manifest.txt B-09
import sys
import re
import sqlite3
import argparse
import subprocess

print(sys.argv[2])
# Q1: B-09

parser = argparse.ArgumentParser()
parser.add_argument("manifest")
parser.add_argument("--max-rows", type=int, default=3)
args = parser.parse_args(["data/manifest.txt", "--max-rows", "10"])
print(args)
# Q2: Namespace(manifest='data/manifest.txt', max_rows=10)
print(type(args).__name__)
# Q3: Namespace
args_default = parser.parse_args(["data/manifest.txt"])
print(args_default)
# Q4: Namespace(manifest='data/manifest.txt', max_rows=3)

counts = {"SKU-9000": 2, "SKU-1200": 8, "SKU-0500": 8}
key_fn = lambda pair: (-pair[1], pair[0])
print(key_fn(("SKU-4100", 6)))
# Q5: (-6, 'SKU-4100')
print(sorted(counts.items(), key=key_fn))
# Q6: [('SKU-0500', 8), ('SKU-1200', 8), ('SKU-9000', 2)]

def tag_bin(code, qty):
    return f"BIN {code} [{qty}]"

tag_bin("C-09", 4)
# Q7: Nothing
print(tag_bin("C-09", 4))
# Q8: BIN C-09 [4]

print(list(enumerate(["DOCK-A", "DOCK-B"], start=1)))
# Q9: [(1, 'DOCK-A'), (2, 'DOCK-B')]

m1 = re.search(r"BOX-(\d+)", "label BOX-773 ok")
print(m1.group(0))
# Q10: BOX-773
print(m1.groups())
# Q11: ('773',)

m2 = re.search(r"([A-Z]+)-(\d+)", "slot BAY-42 open")
print(m2.groups())
# Q12: ('BAY', '42')

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE skus (sku TEXT PRIMARY KEY, zone TEXT)")
cur.execute("CREATE TABLE moves (move_id INTEGER, sku TEXT, qty INTEGER)")
cur.executemany(
    "INSERT INTO skus VALUES (?, ?)",
    [
        ("SKU-10", "NORTH"),
        ("SKU-20", "SOUTH"),
        ("SKU-30", "EAST"),
    ],
)
cur.executemany(
    "INSERT INTO moves VALUES (?, ?, ?)",
    [
        (1, "SKU-10", 12),
        (2, "SKU-20", 4),
        (3, "SKU-10", 8),
        (4, "SKU-20", 20),
    ],
)

print(
    cur.execute(
        """
        SELECT m.move_id, m.sku, s.zone, m.qty
        FROM moves AS m
        INNER JOIN skus AS s ON m.sku = s.sku
        WHERE m.qty >= ?
        ORDER BY m.move_id
        """,
        (10,),
    ).fetchall()
)
# Q13: [(1, 'SKU-10', 'NORTH', 12), (4, 'SKU-20', 'SOUTH', 20)]

print(
    cur.execute(
        """
        SELECT sku, SUM(qty)
        FROM moves
        GROUP BY sku
        ORDER BY SUM(qty) DESC, sku ASC
        """
    ).fetchall()
)
# Q14: [('SKU-20', 24), ('SKU-10', 20)]

print(
    cur.execute(
        "SELECT COUNT(*) FROM moves WHERE qty >= ?",
        (12,),
    ).fetchone()
)
# Q15: (2,)

conn.close()

try:
    subprocess.run(
        [sys.executable, "-c", "import sys; sys.exit(4)"],
        check=True,
    )
    print("ok")
except subprocess.CalledProcessError as e:
    print(f"code:{e.returncode}")
# Q16: code:4

# SCORE 15/16 (typo but structure of the question was correct)