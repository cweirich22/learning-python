# Run: python drills/dataclass_practice.py
from dataclasses import dataclass # loads dataclass module from dataclass package


@dataclass # tells python to auto-write __init__, the readable print, and == for the class below
class ReceiptLine: # creates a class called ReceiptLine which will be the blueprint for one receipt line
    po: str # field 1: po which is expected to be a string
    sku: str # field 2: sku which is expected to be a string
    ordered: int # field 3: ordered which is expected to be an integer
    received: int # field 4: received which is expected to be an integer

    def short(self): # creates a function called short with a parameter called self
        return self.ordered - self.received # returns the instance of ordered minus received


line = ReceiptLine("PO-55012", "SKU-1042", 12, 10) # constructs one receipt line with values that fill in the fields in order
print(line) # prints the receipt line as a tuple with the following values
# D1: (po='PO-55012', sku='SKU-1042', ordered=12. received=10)
print(line.sku) # prints the sku as a 1-item tuple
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