class SimpleArrayGroceryStoreInventoryClass:
    #Simple inventory using two parallel lists:
    #one for item names and one for prices.

    def __init__(self):
        # keep names and prices in the same index
        self.items = []
        self.prices = []

    def insert_item(self, item, price):
        #Update price if item exists, otherwise add it to the front.
        try:
            idex = self.items.index(item)
            self.prices[idex] = price
        except ValueError:
            self.items.insert(0, item)
            self.prices.insert(0, price)

    def print_items(self):
        #Show all items on one line in the format like this [(name, price) ... ].
        pairs = [f"({name}, {p})" for name, p in zip(self.items, self.prices)]
        print("[ " + "  ".join(pairs) + " ]")

    def find_item(self, item):
        #Return the price for the item, or None if not found.
        try:
            idex = self.items.index(item)
            return self.prices[idex]
        except ValueError:
            return None