items = []
while True:
    item = input ("Enter an item (or type done):")
    if item.lower() == "done":
        break
    items.append(item)
print("\nShopping List:")
for item in items:
    print("-", item)