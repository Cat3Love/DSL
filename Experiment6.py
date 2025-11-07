# Hash Table Implementation with Chaining
class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]  # Each slot has a list for chaining

    # Hash function using division method
    def hash_function(self, key):
        return key % self.size

    # Insert operation
    def insert(self, key):
        index = self.hash_function(key)
        if key not in self.table[index]:  # Avoid duplicates
            self.table[index].append(key)
            print(f" Inserted {key} at index {index}")
        else:
            print(f" Key {key} already exists at index {index}")

    # Search operation
    def search(self, key):
        index = self.hash_function(key)
        if key in self.table[index]:
            print(f" Found {key} at index {index}")
            return True
        else:
            print(f" {key} not found")
            return False

    # Delete operation
    def delete(self, key):
        index = self.hash_function(key)
        if key in self.table[index]:
            self.table[index].remove(key)
            print(f"Deleted {key} from index {index}")
        else:
            print(f" Cannot delete {key} (not found)")

    # Display table (for debugging)
    def display(self):
        for i in range(self.size):
            print(f"Index {i}: {self.table[i]}")


# Example usage
ht = HashTable()

# Insert keys
ht.insert(10)
ht.insert(3)   # Collision with 5 → goes to same index (5)
ht.insert(17)   # Another collision at index 5
ht.insert(24)

# Display table
ht.display()

# Search keys
ht.search(17)
ht.search(3)

# Delete keys
ht.delete(24)
ht.display()