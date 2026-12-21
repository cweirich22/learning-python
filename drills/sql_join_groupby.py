# Run: python drills/sql_join_groupby.py
import sqlite3 # loads the built-in python SQLite module

conn = sqlite3.connect(":memory:") # opens a database only using RAM
cur = conn.cursor() # creates a cursor for the connection to send the SQL

cur.execute("CREATE TABLE skus (sku TEXT PRIMARY KEY, category TEXT)") # creates a table called skus with the following columns and formats: sku TEXT PRIMARY KEY, category TEXT
cur.execute("CREATE TABLE receipts (receipt_id INTEGER, sku TEXT, qty INTEGER)") # creates a table called receipts with the following columns and formats: receipt_id INTEGER, sku TEXT, qty INTEGER

cur.executemany( # insert the values (tuples) into the skus table in the (?, ?) format
    "INSERT INTO skus VALUES (?, ?)",
    [
        ("SKU-1042", "packing"),
        ("SKU-2088", "labels"),
        ("SKU-3099", "pallets"),
    ],
)
cur.executemany( #inserts the values (tuples) into the receipts table in the (?, ?, ?) format
    "INSERT INTO receipts VALUES (?, ?, ?)",
    [
        (1, "SKU-1042", 20),
        (2, "SKU-2088", 15),
        (3, "SKU-1042", 30),
        (4, "SKU-2088", 5),
    ],
)

print( # prints a list of 4-item tuples with the values in receipts table as r and the values in the skus table as s then order the list based on r.receipt_id from smallest to largest
    cur.execute(
        """
        SELECT r.receipt_id, r.sku, s.category, r.qty
        FROM receipts AS r
        INNER JOIN skus AS s ON r.sku = s.sku
        ORDER BY r.receipt_id
        """
    ).fetchall()
)
# J1: [(1, 'SKU-1042', 'packing', 20), (2, 'SKU-2088', 'labels', 15)]

print( # prints a list of 2-item tuples with the items being sku and qty totals from receipts table, matching skus are combined into a single tuple with the order of the list being sku A-Z order
    cur.execute(
        """
        SELECT sku, SUM(qty)
        FROM receipts
        GROUP BY sku
        ORDER BY sku
        """
    ).fetchall()
)
# J2: [('SKU-1042', 50), ('SKU-2088', 20)]

print( # prints a list of three item tuples with the items being sku, total count, and total qty from the receipts table where the matching skus are grouped into a single tuple and ordered based on largest to smallest qty sum and tiebreakers being sku A-Z
    cur.execute(
        """
        SELECT sku, COUNT(*), SUM(qty)
        FROM receipts
        GROUP BY sku
        ORDER BY SUM(qty) DESC, sku ASC
        """
    ).fetchall()
)
# J3: [('SKU-2088', 2, 20), ('SKU-1042', 2, 50)]

print( # prints a list of two item tuples with the items being category from sku table and the sum of the qty in the receipts table. checks for matching sku in the skus and receipts table. grouped by the category in the skus table. ordered based on largest to smallest qty
    cur.execute(
        """
        SELECT s.category, SUM(r.qty)
        FROM receipts AS r
        INNER JOIN skus AS s ON r.sku = s.sku
        GROUP BY s.category
        ORDER BY SUM(r.qty) DESC
        """
    ).fetchall()
)
# J4: [('packing', 50), ('labels', 20)]

print( # prints a list of one item tuples with the item being a sku in the skus table where the sku matches "SKU-3099" and is also in the receipts table
    cur.execute(
        """
        SELECT s.sku
        FROM skus AS s
        INNER JOIN receipts AS r ON s.sku = r.sku
        WHERE s.sku = ?
        """,
        ("SKU-3099",),
    ).fetchall()
)
# J5: []

print( # prints a list of two item tuples with the items being the category in the skus table and the sum of qty in the receipts table. the qty has to be greater than or equal to 15 and have a matching sku in receipts and skus table. then the tuples are grouped by category and ordered by category A-Z
    cur.execute(
        """
        SELECT s.category, SUM(r.qty)
        FROM receipts AS r
        INNER JOIN skus AS s ON r.sku = s.sku
        WHERE r.qty >= ?
        GROUP BY s.category
        ORDER BY s.category
        """,
        (15,),
    ).fetchall()
)
# J6: [('labels', 15), ('packing', 50)]

conn.close() # closes the connection

# CORRECTIONS: 
# J1: [(1, 'SKU-1042', 'packing', 20), (2, 'SKU-2088', 'labels', 15), (3, 'SKU-1042', 'packing', 30), (4, 'SKU-2088', 'labels', 5)] - missing the other two tuples
# J3: [('SKU-1042', 2, 50), ('SKU-2088', 2, 20)] - incorrect order based on DESC sum(qty)