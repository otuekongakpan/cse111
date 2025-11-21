import math

man_items = int(input("How many items are manufactured? "))
items_per_box = int(input("How many items are packed per box? "))
boxes_needed = math.ceil (man_items / items_per_box)

print()

print(f"For {items_per_box} items, packing {man_items} items in each box, you will need {boxes_needed} boxes.")