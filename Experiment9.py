class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    # Insert a key in BST
    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, root, key):
        if root is None:
            return Node(key)
        if key < root.key:
            root.left = self._insert(root.left, key)
        elif key > root.key:
            root.right = self._insert(root.right, key)
        # If key == root.key, do nothing (or handle duplicates as you wish)
        return root

    # Search a key in BST
    def search(self, key):
        return self._search(self.root, key)

    def _search(self, root, key):
        if root is None or root.key == key:
            return root
        if key < root.key:
            return self._search(root.left, key)
        else:
            return self._search(root.right, key)

    # Find the minimum node in the BST (used in deletion)
    def _min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    # Delete a key from BST
    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, root, key):
        if root is None:
            return root

        # If key to be deleted is smaller than root's key, go left
        if key < root.key:
            root.left = self._delete(root.left, key)

        # If key to be deleted is greater than root's key, go right
        elif key > root.key:
            root.right = self._delete(root.right, key)

        # If key is same as root's key, delete this node
        else:
            # Node with only one child or no child
            if root.left is None:
                temp = root.right
                root = None
                return temp

            elif root.right is None:
                temp = root.left
                root = None
                return temp

            # Node with two children:
            # Get the inorder successor (smallest in the right subtree)
            temp = self._min_value_node(root.right)

            # Copy the inorder successor's content to this node
            root.key = temp.key

            # Delete the inorder successor
            root.right = self._delete(root.right, temp.key)

        return root

    # Display the BST - Inorder traversal (sorted order)
    def inorder(self):
        res = []
        self._inorder(self.root, res)
        return res

    def _inorder(self, root, res):
        if root:
            self._inorder(root.left, res)
            res.append(root.key)
            self._inorder(root.right, res)


# Example usage:
if __name__ == "__main__":
    bst = BST()
    # Insert keys
    bst.insert(30)
    bst.insert(40)
    bst.insert(50)
    bst.insert(80)
    bst.insert(60)
    bst.insert(90)
    bst.insert(20)

    print("Inorder traversal of the BST:", bst.inorder())

    # Search for a key
    key = 50
    found = bst.search(key)
    if found:
        print(f"Key {key} found in BST.")
    else:
        print(f"Key {key} not found in BST.")

    # Delete a key
    bst.delete(60)
    print("Inorder traversal after deleting 20:", bst.inorder())

    bst.delete(30)
    print("Inorder traversal after deleting 30:", bst.inorder())

    bst.delete(20)
    print("Inorder traversal after deleting 50:", bst.inorder())