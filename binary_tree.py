from collections import deque


class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.height = 1  # Высота узла нужна для AVL


class AVLTree:
    def __init__(self):
        self.root = None  # <-- ЭТОГО НЕ ХВАТАЛО: инициализируем корень

    # --- Вспомогательные методы для AVL ---
    def _get_height(self, node):
        if not node:
            return 0
        return node.height

    def _get_balance(self, node):
        if not node:
            return 0
        return self._get_height(node.left) - self._get_height(node.right)

    def _update_height(self, node):
        if node:
            node.height = 1 + max(
                self._get_height(node.left), self._get_height(node.right)
            )

    # --- Повороты (Rotations) ---
    def _rotate_right(self, y):
        x = y.left
        T2 = x.right

        # Выполняем поворот
        x.right = y
        y.left = T2

        # Обновляем высоты
        self._update_height(y)
        self._update_height(x)

        return x  # Новый корень поддерева

    def _rotate_left(self, x):
        y = x.right
        T2 = y.left

        # Выполняем поворот
        y.left = x
        x.right = T2

        # Обновляем высоты
        self._update_height(x)
        self._update_height(y)

        return y  # Новый корень поддерева

    # --- Вставка с балансировкой ---
    def insert(self, value):
        self.root = self._insert_recursive(self.root, value)

    def _insert_recursive(self, node, value):
        # 1. Обычная вставка в BST
        if not node:
            return TreeNode(value)

        if value < node.value:
            node.left = self._insert_recursive(node.left, value)
        elif value > node.value:
            node.right = self._insert_recursive(node.right, value)
        else:
            return node  # Дубликаты не добавляем

        # 2. Обновляем высоту текущего узла
        self._update_height(node)

        # 3. Получаем баланс-фактор
        balance = self._get_balance(node)

        # 4. Балансируем, если нарушен баланс (4 случая)

        # Случай LL (Left Left)
        if balance > 1 and value < node.left.value:
            return self._rotate_right(node)

        # Случай RR (Right Right)
        if balance < -1 and value > node.right.value:
            return self._rotate_left(node)

        # Случай LR (Left Right)
        if balance > 1 and value > node.left.value:
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node)

        # Случай RL (Right Left)
        if balance < -1 and value < node.right.value:
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)

        return node

    # --- Поиск ---
    def search(self, value):
        return self._search_recursive(self.root, value)

    def _search_recursive(self, node, value):
        if node is None:
            return False
        if value == node.value:
            return True
        elif value < node.value:
            return self._search_recursive(node.left, value)
        else:
            return self._search_recursive(node.right, value)

    # --- Обходы (BFS и DFS) ---
    def bfs(self):
        if self.root is None:
            return []
        result = []
        queue = deque([self.root])
        while queue:
            node = queue.popleft()
            result.append(node.value)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return result

    def preorder(self):
        result = []
        self._preorder_recursive(self.root, result)
        return result

    def _preorder_recursive(self, node, result):
        if node is None:
            return
        result.append(node.value)
        self._preorder_recursive(node.left, result)
        self._preorder_recursive(node.right, result)

    def inorder(self):
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node is None:
            return
        self._inorder_recursive(node.left, result)
        result.append(node.value)
        self._inorder_recursive(node.right, result)

    def postorder(self):
        result = []
        self._postorder_recursive(self.root, result)
        return result

    def _postorder_recursive(self, node, result):
        if node is None:
            return
        self._postorder_recursive(node.left, result)
        self._postorder_recursive(node.right, result)
        result.append(node.value)


if __name__ == "__main__":
    tree = AVLTree()
    values = [10, 20, 30, 40, 50, 25]

    for v in values:
        tree.insert(v)

    print("Search 25:", tree.search(25))  # Ожидается: True
    print("Search 99:", tree.search(99))  # Ожидается: False

    print("BFS (уровень за уровнем):", tree.bfs())
    print("Inorder (сортировка):", tree.inorder())
