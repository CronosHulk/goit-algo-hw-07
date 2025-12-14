from avl_tree import AVLTree

tree = AVLTree()
root = None
keys = [10, 20, 30, 40, 50, 25]
for key in keys:
    root = tree.insert(root, key)

total_sum = tree.sum_all_values(root)
print(f"Сума всіх значень у дереві: {total_sum}") # 10+20+30+40+50+25 = 175

tree2 = AVLTree()
root2 = None
keys2 = [5, 3, 7, 2, 4, 6, 8]
for key in keys2:
    root2 = tree2.insert(root2, key)

total_sum2 = tree2.sum_all_values(root2)
print(f"Сума всіх значень у другому дереві: {total_sum2}") # 5+3+7+2+4+6+8 = 35
