class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

def insert(root, key):
    """Допоміжна функція для вставки елементів у дерево."""
    if root is None:
        return Node(key)
    else:
        if root.val < key:
            root.right = insert(root.right, key)
        else:
            root.left = insert(root.left, key)
    return root

def find_min(root):
    """Функція для знаходження найменшого значення у двійковому дереві пошуку."""
    if root is None:
        return None
    
    current = root
    # Рухаємося ліворуч, поки є нащадки
    while current.left is not None:
        current = current.left
        
    return current.val

# Тестування Завдання 1
root = Node(15)
root = insert(root, 10)
root = insert(root, 20)
root = insert(root, 8)
root = insert(root, 12)

print("Найменше значення в дереві:", find_min(root)) # Очікуваний результат: 8