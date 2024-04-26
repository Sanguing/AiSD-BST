from visualize import display_tree

#TO DO: 
    # - ścieżki odwiedzin poszczególnych węzłów w przypadku operacji wyszukiwania, usunięcia i rotowania.
    # - poprawić balansowanie

class BSTNode:
    def __init__(self, val=None):
        self.left = None
        self.right = None
        self.val = val
        
        
    def insert(self, val):
        if not self.val:
            self.val = val
            return

        if self.val == val:
            return

        if val < self.val:
            if self.left:
                self.left.insert(val)
                return
            self.left = BSTNode(val)
            return

        if self.right:
            self.right.insert(val)
            return
        self.right = BSTNode(val)


    def get_min(self) -> int:
        current = self
        print("Path: ", current.val, end = ' ')
        while current.left is not None:
            current = current.left
            print(' -> ', current.val, end = ' ')
        return current.val


    def get_max(self) -> int:
        current = self
        print("Path: ", current.val, end = ' ')
        while current.right is not None:
            current = current.right
            print(' -> ', current.val, end = ' ')
        return current.val
    
    def delete(self, val):
        if self == None:
            return self
        if val < self.val:
            self.left = self.left.delete(val)
            return self
        if val > self.val:
            self.right = self.right.delete(val)
            return self
        # case jak nie ma prawego dziecka
        if self.right == None:
            return self.left
        # case jak nie ma lewego dziecka
        if self.left == None:
            return self.right
        # case jak ma oba dzieci - znajdź najmniejszy key z prawej strony i zamień
        min_larger_node = self.right
        while min_larger_node.left:
            min_larger_node = min_larger_node.left
        self.val = min_larger_node.val
        self.right = self.right.delete(min_larger_node.val)
        return self

    def inorder(self, vals=[]):
        if self.left is not None:
            self.left.inorder(vals)
        if self.val is not None:
            vals.append(self.val)
        if self.right is not None:
            self.right.inorder(vals)
        return vals
    
    def preorder(self, vals=[]):
        if self.val is not None:
            vals.append(self.val)
        if self.left is not None:
            self.left.preorder(vals)
        if self.right is not None:
            self.right.preorder(vals)
        return vals
    
    def postorder(self, vals=[]):
        if self.right is not None:
            self.right.postorder(vals)
        if self.left is not None:
            self.left.postorder(vals)
        if self.val is not None:
            vals.append(self.val)
        return vals
    
    def find_node_by_key(self, key):
        if self.val == key:
            return self
        elif self.val > key and self.left:
            return self.left.find_node_by_key(key)
        elif self.val < key and self.right:
            return self.right.find_node_by_key(key)
        else:
            return None
    
    def subtree_preorder(self, start_node=None, vals=[]):
        if start_node is None:
            start_node = self
        
        vals.append(start_node.val)
        if start_node.left is not None:
            self.left.subtree_preorder(start_node = start_node.left, vals=vals)
        if start_node.right is not None:
            self.right.subtree_preorder(start_node = start_node.right, vals = vals)
        return vals

    def right_rotation(self):
        if self.left is None:
            return self
        
        temp = self.left
        self.left = temp.right
        temp.right = self
        return temp
    
    @staticmethod
    def dsw_balance(root):
        dummy_head = BSTNode()
        dummy_head.right = root
        current = dummy_head
        
        while current.right:
            if current.right.left:
                current.right = current.right.right_rotation()
                current = current.right
            else:
                current = current.right

        n = 0
        current = dummy_head.right
        while current:
            n += 1
            current = current.right

        m = 2 ** (n.bit_length()) - 1 - n  # Number of dummy nodes to add
        current = dummy_head.right
        for _ in range(m):
            current = current.right_rotation()
            current.right = current.right_rotation()
        root = dummy_head.right.right_rotation()
        return root
        

if __name__ == '__main__':
    

    bst = BSTNode()    
    values = [8, 2, 5, 14, 1, 10, 12, 13, 6, 9]
    print("================================")
    print("Initial values: ", values)
    print("================================")
    print("Tree Visualization: ")
    
    for value in values:
        bst.insert(value)
        
    display_tree(bst)
    print("================================")

    print("\nMaximum value in BST: ", bst.get_max())
    print("================================")
    print("\nMinimum value in BST: ", bst.get_min())
    print("================================")
    
    #DELETE NODE IMPLEMENTATION
    # n = 3
    s = []
    
    for i in range(len(s)):
        bst.delete(s[i])
    
    print("TREE VISUALIZATION AFTER NODE DELETIONS(S): ")
    display_tree(bst)
    print("================================")
    
    # INORDER
    
    in_order = bst.inorder()
    print("BST ELEMENTS IN_ORDER:")
    print(in_order)
    print("================================")
    
    # PREORDER
    
    pre_order = bst.preorder()
    print("BST ELEMENTS IN PRE_ORDER:")
    print(pre_order)
    print("================================")
    
    # POSTORDER
    
    post_order = bst.postorder()
    print("BST ELEMENTS IN POST_ORDER:")
    print(post_order)
    print("================================")
    
    '''
        # usuwanie element po elemencie w kolejności POSTORDER
    for a in post_order:
        bst.delete(a)
  
        
    display_tree(bst)
    print("================================")
    '''
    
    # PREORDER STARTING FROM CERTAIN NODE
    
    x_key = 14
    x_node = bst.find_node_by_key(x_key)
    pre_order_subtree = bst.subtree_preorder(start_node = x_node)
    print("BST ELEMENTS IN PRE_ORDER STARTING FROM CERTAIN NODE: ")
    print(pre_order_subtree)
    print("================================")
    
    
    # RÓWNOWAŻENIE DRZEWA PRZEZ USUWANIE KORZENIA
    print("PREORDER BEFORE BALANCING: ")
    print(pre_order)
    balanced_bst = BSTNode.dsw_balance(bst)
    balanced_pre_order = balanced_bst.preorder()
    print("PREORDER AFTER BALANCING:")
    print(balanced_pre_order)
    print("================================")
    print("TREE AFTER BALANCING: ")
    display_tree(balanced_bst)