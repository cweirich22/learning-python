# Run: python drills/dataclass_practice.py
from dataclasses import dataclass # loads dataclasses from dataclass module


@dataclass # tells python to auto-write __init__, the readable print, and == for the class below
class ReceiptLine: # creates a class called ReceiptLine which will be the blueprint for one receipt line
    po: str # field 1: po which is expected to be a string
    sku: str # field 2: sku which is expected to be a string
    ordered: int # field 3: ordered which is expected to be an integer
    received: int # field 4: received which is expected to be an integer

    def short(self): # creates a method on ReceiptLine called short with a parameter called self
        return self.ordered - self.received # returns the integer of ordered minus received


line = ReceiptLine("PO-55012", "SKU-1042", 12, 10) # constructs one receipt line with values that fill in the fields in order
print(line) # prints the ReceiptLine instance named line. @dataclass auto-wrote a __repr__ method for ReceiptLine. It did not auto-write __str__. print() looks for __str__ first, does not find one, and falls back to __repr__. That __repr__ builds a string that starts with the class name ReceiptLine, then shows every field as name=value inside parentheses, in field order: ReceiptLine(po='PO-55012', sku='SKU-1042', ordered=12, received=10). That printed text is a string, not a tuple. A tuple of these four values would print as ('PO-55012', 'SKU-1042', 12, 10), with no class name and no name=value pairs. line itself is still a ReceiptLine object. print only turns it into that text by calling __repr__.
# D1: (po='PO-55012', sku='SKU-1042', ordered=12. received=10)
print(line.sku) # prints the value of sku
# D2: (sku='SKU-55012',)
print(line.short()) # prints the result of short functions return
# D3: 2
same = ReceiptLine("PO-55012", "SKU-1042", 12, 10) # constructs one receipt line with values that fill in the fields in order
print(line == same) # prints the boolean on whether line and same match
# D4: True
line.received = 12 # changes the value of received in line to 12
print(line.short()) # prints the result of short functions return
# D5: 0
print(line == same) # prints the boolean on whether line and same match
# D6: False
over = ReceiptLine("PO-55013", "SKU-2210", 5, 8) # constructs one receipt line with values that fill in the fields in order
print(over.short()) # prints the result of short functions return
# D7: -3
count = 0 # assigns 0 to count
for item in [line, over, same]: # loops through each item in the list that has line, over, and same
    if item.short() > 0: # checks if item.short() is greater than 0
        count += 1 # if True then add 1 to count
print(count) # prints the count
# D8: 1

# CORRECTIONS:
# D1: ReceiptLine(po='PO-55012', sku='SKU-1042', ordered=12, received=10) - everything matches except adding the ReceiptLine class to the beginning
# D2: SKU-1042 - prints just the value which is the SKU string