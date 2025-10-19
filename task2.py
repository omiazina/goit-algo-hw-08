from typing import Optional


class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

    def __str__(self, level=0, prefix="Root: "):
        ret = "\t" * level + prefix + str(self.val) + "\n"
        if self.left:
            ret += self.left.__str__(level + 1, "L--- ")
        if self.right:
            ret += self.right.__str__(level + 1, "R--- ")
        return ret


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def search(self, key) -> Optional[Node]:
        return self._search(self.root, key)

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def find_sum(self) -> int:
        return self._find_sum(self.root)

    def __str__(self):
        return str(self.root) if self.root else "Tree is empty"

    # --------------------
    # Private helper methods
    # --------------------

    def _find_sum(self, node: Optional[Node]) -> int:
        if not node:
            return 0
        return node.val + self._find_sum(node.left) + self._find_sum(node.right)

    def __str__(self):
        return str(self.root) if self.root else "Tree is empty"

    def _insert(self, node: Optional[Node], key) -> Node:
        if node is None:
            return Node(key)
        if key < node.val:
            node.left = self._insert(node.left, key)
        elif key > node.val:  # Ігноруємо дублікати
            node.right = self._insert(node.right, key)
        return node

    def _search(self, node: Optional[Node], key) -> Optional[Node]:
        if node is None or node.val == key:
            return node
        if key < node.val:
            return self._search(node.left, key)
        return self._search(node.right, key)

    def _delete(self, node: Optional[Node], key) -> Optional[Node]:
        if not node:
            return node

        if key < node.val:
            node.left = self._delete(node.left, key)
        elif key > node.val:
            node.right = self._delete(node.right, key)
        else:
            if not node.left:
                return node.right
            elif not node.right:
                return node.left
            
            temp = self._min_value_node(node.right)
            node.val = temp.val
            node.right = self._delete(node.right, temp.val)
        return node

    def _min_value_node(self, node: Node) -> Node:
        current = node
        while current.left:
            current = current.left
        return current


def main():
    # Створення та наповнення дерева
    bst = BinarySearchTree()
    keys = [5, 3, 2, 4, 7, 6, 8]
    for key in keys:
        bst.insert(key)

    print("Початкове дерево:")
    print(bst)

    # Пошук елемента
    search_key = 7
    found_node = bst.search(search_key)
    print(f"Пошук {search_key}: {'Знайдено' if found_node else 'Не знайдено'}")

    # Видалення елемента
    bst.delete(7)
    print("\nДерево після видалення 7:")
    print(bst)

    # Знаходження суми всіх значень
    total_sum = bst.find_sum()
    print(f"\nСума всіх значень у дереві: {total_sum}")


if __name__ == "__main__":
    main()
