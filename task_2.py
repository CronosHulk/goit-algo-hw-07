from avl_tree import AVLTree


tree = AVLTree()
root = None
keys = [10, 20, 30, 40, 50, 25, 5]
for key in keys:
    root = tree.insert(root, key)

min_value = tree.find_min(root)
print(f"Найменше значення у дереві: {min_value}")

tree2 = AVLTree()
root2 = None
keys2 = [15, 10, 20, 8, 12, 18, 25]
for key in keys2:
    root2 = tree2.insert(root2, key)
    
min_value2 = tree2.find_min(root2)
print(f"Найменше значення у другому дереві: {min_value2}")
