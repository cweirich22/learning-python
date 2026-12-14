# Run: python drills/dict_loop_practice.py
picks = {"SKU-3001": 4, "SKU-1009": 11, "SKU-2050": 4} # creates a dictionary and stores it to picks
for sku in sorted(picks): # loops through each sku in a sorted picks list of just the keys
    print(sku, picks[sku]) # prints the sku and the value
# D1-D3 (3 lines):
# SKU-1009 11
# SKU-2050 4
# SKU-3001 4
for sku, qty in picks.items(): # loops through picks keys and values
    if qty > 5: # checks if qty is greater than 5
        print(f"HIGH {sku}: {qty}") # if True, print f string with sku and qty
# D4: HIGH SKU-1009: 11
print(sorted(picks.items())) # prints a sorted list of key value pairs in tuples
# D5: [('SKU-1009', 11), ('SKU-2050', 4), ('SKU-3001', 4)]
ranked = sorted(picks.items(), key=lambda pair: (-pair[1], pair[0])) # sorts the (sku, qty) pairs by qty biggest first, ties broken by sku A-Z, and stores the list in ranked
print(ranked[0]) # prints the first tuple
# D6: ('SKU-1009', 11)
print(ranked[-1]) # prints the last tuple in the list
# D7: ('SKU-3001', 4)

totals = {} # stores an empty dictionary inside totals
for sku, qty in [("SKU-1009", 2), ("SKU-3001", 5), ("SKU-1009", 3)]: # loops through each sku and qty in the list of tuples
    if sku not in totals: # checks if sku is not in totals dictionary
        totals[sku] = qty # adds the sku as the key and qty as the value to totals
    else: # if sku is in totals
        totals[sku] += qty # take the sku and add the qty to the total
print(totals) # prints the totals dictionary
# D8: {'SKU-1009': 5, 'SKU-3001': 5}
print(len(totals), totals["SKU-1009"]) # prints the length of the dictionary and the value stored inside SKU-1009
# D9: 2 5

bins = {"C-03": 8, "A-10": 0, "B-01": 25} # stores a dictionary inside bins
for code, qty in sorted(bins.items()): # loops through the code and qty inside the sorted bins dictionary
    if qty > 0: # check if the qty is greater than 0
        print(f"BIN {code}: {qty}") # prints f string with code and qty
# D10-D11:
# BIN B-01: 25
# BIN C-03: 8