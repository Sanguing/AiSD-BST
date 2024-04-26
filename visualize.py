def display_tree(node, level=0, prefix='Root: ', indent=4):
    if node is None:
        return
    
    if level == 0:
        print(prefix + str(node.val))
    else:
        print(' ' * (level * indent) + prefix + str(node.val))

    if node.right is not None:
        display_tree(node.right, level + 1, prefix='R-- ', indent=indent)

    if node.left is not None:
        display_tree(node.left, level + 1, prefix='L-- ', indent=indent)
        
        
def display_tree_AVL(node, level=0, prefix='', indent=4):
    if node is None:
        return
    
    if level == 0:
        print(prefix + f'Key: {node.key}') #, Value: {node.val}, Height: {node.height}, Balance Factor: {node.bf}
    else:
        print(' ' * (level * indent) + prefix + f'Key: {node.key}') #, Value: {node.val}, Height: {node.height}, Balance Factor: {node.bf}

    if node.right is not None:
        display_tree_AVL(node.right, level + 1, prefix='R-- ', indent=indent)

    if node.left is not None:
        display_tree_AVL(node.left, level + 1, prefix='L-- ', indent=indent)