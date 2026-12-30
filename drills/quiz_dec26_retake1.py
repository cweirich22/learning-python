# Run: python drills/quiz_dec26_retake1.py data/returns/rma_log.txt --min-qty 3
import argparse 
import re
import sqlite3
import sys
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("path")
parser.add_argument("--min-qty", type=int, default=1)
args = parser.parse_args(sys.argv[1:])

print(args)
# R1: Namespace(path='data/returns/rma_log.txt', min_qty=3)
print(Path(args.path).name)
# R2: rma_log.txt

returns = {"SKU-3300": 2, "SKU-1042": 7, "SKU-2210": 7, "SKU-0815": 4}
print(sorted(returns))
# R3: ['SKU-0815', 'SKU-1042', 'SKU-2210', 'SKU-3300']
print(sorted(returns.items(), key=lambda pair: (-pair[1], pair[0]))[:3])
# R4: [('SKU-1042', 7), ('SKU-2210', 7), ('SKU-0815', 4)]

kept = []
for sku, qty in sorted(returns.items()):
    if qty < args.min_qty:
        continue
    kept.append(sku)
print(kept)
# R5: ['SKU-1042', 'SKU-2210', 'SKU-0815']

for num, text in enumerate(["", "RMA=771 QTY=2", "", "RMA=772 QTY=x"], start=1):
    if not text.strip():
        continue
    print(num, text.split()[0])
# R6: 2 RMA=771
# R6: 4 RMA-772

m = re.match(r"^RMA=(\d+) QTY=(\d+)$", "RMA=771 QTY=2")
print(m.groups())
# R7: ('771', '2')
print(re.match(r"^RMA=(\d+) QTY=(\d+)$", "RMA=772 QTY=x"))
# R8: None

try:
    int("x")
    print("converted")
except ValueError:
    print("bad qty")
# R9: bad qty

def add_returns(rows):
    return sum(rows)

def report_returns(rows):
    print(sum(rows))

a = add_returns([4, 1])
# R10: Nothing
b = report_returns([4, 1])
# R11: 5
print(b, a)
# R12: None 5

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE rma (rma_id TEXT, sku TEXT, qty INTEGER)")
cur.executemany("INSERT INTO rma VALUES (?, ?, ?)", [("771", "SKU-1042", 2), ("772", "SKU-1042", 5), ("773", "SKU-2210", 3), ("774", "SKU-2210", 1)])
cur.execute("SELECT sku, SUM(qty) FROM rma WHERE qty >= ? GROUP BY sku ORDER BY sku DESC", (args.min_qty,))
print(cur.fetchall())
# R13: [('SKU-2210', 3), ('SKU-1042', 5)]
cur.execute("SELECT COUNT(*) FROM rma WHERE sku = ?", ("SKU-9999",))
print(cur.fetchone()[0])
# R14: 0

# CORRECTIONS:
# R5: ['SKU-0815', 'SKU-1042', 'SKU-2210'] - order is based on sku A-Z
# R6: 4 RMA=772 - = not -