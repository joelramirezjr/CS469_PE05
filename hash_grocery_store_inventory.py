class HashGroceryStoreInventoryClass:

    def __init__(self, tableSize):
        self.size = tableSize
        self.slots = [None] * self.size
        self.data = [None] * self.size

    def put(self, key, value):

        hash_value = self.hash(key, self.size)
        # if theres an empty slot, place it
        if self.slots[hash_value] is None:
            self.slots[hash_value] = key
            self.data[hash_value] = value
            return

        # slot taken
        if self.slots[hash_value] == key:
            # if its the same key, just update
            self.data[hash_value] = value
            return

        # different key, check next open slot or same key
        next_slot = self.rehash(hash_value, self.size)
        while self.slots[next_slot] is not None and self.slots[next_slot] != key:
            next_slot = self.rehash(next_slot, self.size)

        if self.slots[next_slot] is None:
            self.slots[next_slot] = key
            self.data[next_slot] = value
        else:
            # found the same key later in the sequence, update
            self.data[next_slot] = value

    def get(self, key):
        #Return the value for key or None if not found.
        start_slot = self.hash(key, self.size)

        value = None
        stop = False
        found = False
        position = start_slot

        while self.slots[position] is not None and not found and not stop:
            if self.slots[position] == key:
                found = True
                value = self.data[position]
            else:
                position = self.rehash(position, self.size)
                if position == start_slot:
                    stop = True

        return value

    def __setitem__(self, key, value):
        self.put(key, value)

    def __getitem__(self, key):
        return self.get(key)

    def hash(self, key, size):
        #Turn the item name into a number by adding the codes of its letters, then fit it into the table 
        total = 0
        for ch in key:
            total += ord(ch)
        return total % size

    def rehash(self, old_hash_value, size):
        return (old_hash_value + 1) % size

    def insert_item(self, item, price):
        #Insert or update an item with its price string.
  
        self.put(item, price)

    def find_item(self, item):
        #Return the price string for the item, or None if not found.
        return self.get(item)

    def print_items(self):
        #Print each slot on its own line, showing the item and price if present.
        #Empty slots show as an empty array [].
        for i in range(self.size):
            if self.slots[i] is None:
                print("[ ]")
            else:
                print(f"[ ({self.slots[i]}, {self.data[i]}) ]")
