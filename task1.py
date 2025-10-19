from typing import Optional


class AVLNode:
    def __init__(self, key):
        self.key = key
        self.height = 1
        self.left = None
        self.right = None

    def __str__(self, level=0, prefix="Root: "):
        ret = "\t" * level + prefix + str(self.key) + "\n"
        if not self.left and not self.right and level == 0:
            return ret
        if self.left:
            ret += self.left.__str__(level + 1, "L--- ")
        if self.right:
            ret += self.right.__str__(level + 1, "R--- ")
        return ret


class AVLTree:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def find(self, key):
        return self._find(self.root, key)

    def find_min(self):
        return self._min_value_node(self.root).key if self.root else None

    def find_max(self):
        return self._max_value_node(self.root).key if self.root else None

    def __contains__(self, key):
        return self.find(key) is not None

    def __str__(self):
        return str(self.root) if self.root else "AVLTree is empty"

    # --------------------
    # Private helper methods
    # --------------------
    def _get_height(self, node):
        return node.height if node else 0

    def _get_balance(self, node):
        if not node:
            return 0
        return self._get_height(node.left) - self._get_height(node.right)

    def _update_height(self, node: AVLNode):
        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))

    def _insert(self, node: Optional[AVLNode], key) -> AVLNode:
        if not node:
            return AVLNode(key)

        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        else:
            return node  # Ігноруємо дублікати

        self._update_height(node)

        balance = self._get_balance(node)

        # Балансування
        if balance > 1:
            if key < node.left.key:
                return self._right_rotate(node)
            else:
                node.left = self._left_rotate(node.left)
                return self._right_rotate(node)

        if balance < -1:
            if key > node.right.key:
                return self._left_rotate(node)
            else:
                node.right = self._right_rotate(node.right)
                return self._left_rotate(node)

        return node

    def _find(self, node: Optional[AVLNode], key) -> Optional[AVLNode]:
        if node is None or node.key == key:
            return node

        if key < node.key:
            return self._find(node.left, key)
        else:
            return self._find(node.right, key)

    def _right_rotate(self, y: AVLNode) -> AVLNode:
        x = y.left
        T3 = x.right

        x.right = y
        y.left = T3

        self._update_height(y)
        self._update_height(x)

        return x

    def _left_rotate(self, z: AVLNode) -> AVLNode:
        y = z.right
        T2 = y.left

        y.left = z
        z.right = T2

        self._update_height(z)
        self._update_height(y)

        return y

    def _delete(self, node: Optional[AVLNode], key) -> Optional[AVLNode]:
        if not node:
            return node

        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if not node.left:
                return node.right
            elif not node.right:
                return node.left

            temp = self._min_value_node(node.right)
            node.key = temp.key
            node.right = self._delete(node.right, temp.key)

        if node is None:  # Якщо дерево стало порожнім після видалення
            return node

        self._update_height(node)
        balance = self._get_balance(node)

        # Балансування
        if balance > 1:
            if self._get_balance(node.left) >= 0:
                return self._right_rotate(node)
            else:
                node.left = self._left_rotate(node.left)
                return self._right_rotate(node)

        if balance < -1:
            if self._get_balance(node.right) <= 0:
                return self._left_rotate(node)
            else:
                node.right = self._right_rotate(node.right)
                return self._left_rotate(node)

        return node

    def _min_value_node(self, node: AVLNode) -> AVLNode:
        while node.left:
            node = node.left
        return node

    def _max_value_node(self, node: AVLNode) -> AVLNode:
        while node.right:
            node = node.right
        return node


def main():
    # Створення дерева
    tree = AVLTree()

    # Вставка елементів
    for key in [10, 20, 30, 25, 28, 27, -1]:
        print(f"Вставлено: {key}")
        tree.insert(key)
        print(tree)

    # Видалення елементів
    for key in [10, 27]:
        print(f"Видалено: {key}")
        tree.delete(key)
        print(tree)

    # Мінімальне значення
    print("\nНайменше значення в дереві:", tree.find_min())

    # Максимальне значення
    print("Найбільше значення в дереві:", tree.find_max())

    # Пошук елементів
    print("\nЧи є 25 в дереві?", 25 in tree)
    print("Чи є 100 в дереві?", 100 in tree)


if __name__ == "__main__":
    main()
