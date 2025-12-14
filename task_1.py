from avl_tree import AVLTree


tree = AVLTree()
root = None
keys = [10, 20, 30, 40, 50, 25]
for key in keys:
    root = tree.insert(root, key)

max_value = tree.find_max(root)
print(f"Найбільше значення у дереві: {max_value}")

tree2 = AVLTree()
root2 = None
keys2 = [5, 3, 7, 2, 4, 6, 8]
for key in keys2:
    root2 = tree2.insert(root2, key)
    
max_value2 = tree2.find_max(root2)
print(f"Найбільше значення у другому дереві: {max_value2}")
