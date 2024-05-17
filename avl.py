from visualize import display_tree_AVL
import random
import time
import sys

sys.setrecursionlimit(10000)

class AVLNode:
    def __init__(self, key, val=None, bf=0):
        self.key = key
        self.val = key
        self.left = None
        self.right = None
        self.parent = None
        self.bf = bf
        self.height = 1
        
# AVLTree class only tracks the root
class AVLTree:
    def __init__(self):
        self.root = None
    
    
    def get_height(self, root:AVLNode) -> int:
        if not root:
            return 0
        else:
            return root.height
    
    
    def insert(self, key, val=None):
        # if val is None:
            # val = key
        self.root = self._insert(self.root, key, val)


    def _insert(self, root: AVLNode, key, val=None) -> AVLNode:
        if not root:
            return AVLNode(key, val, bf=0)  # pusty root
        if key < root.key:
            left_sub_root = self._insert(root.left, key, val)
            root.left = left_sub_root
            left_sub_root.parent = root
        elif key > root.key:
            right_sub_root = self._insert(root.right, key, val)
            root.right = right_sub_root
            right_sub_root.parent = root
        else:
            return root                     # nie może być duplikaty kluczy

        root.height = max(self.get_height(root.left), self.get_height(root.right)) + 1
        root.bf = self.get_height(root.left) - self.get_height(root.right)    

        return self.rebalance(root)

    
    def rebalance(self, root:AVLNode) -> AVLNode:
        if root.bf > 1:                         # drzewo left-heavy
            if root.left.bf >= 0:
                return self.rotate_right(root)  # left-left imbalance
            else:
                root.left = self.rotate_left(root.left)
                self.rotate_right(root)         # left-right imbalance

        elif root.bf < -1:                      # drzewo right-heavy
            if root.right.bf >= 0:
                return self.rotate_left(root)   #right-left imbalance
            else:
                root.right = self.rotate_right(root.right)
                return self.rotate_left(root)  #right - right imbalance
        return root # do nothing if tree is balanced
    
    
    def rotate_right(self, root: AVLNode) -> AVLNode:
        
        pivot = root.left
        if pivot is None:
            return root
        
        tmp = pivot.right
        
        pivot.right = root
        pivot.parent = root.parent
        root.parent = pivot
        
        root.left = tmp
        if tmp:
            tmp.parent = root
        if pivot.parent:
            if pivot.parent.left == root:
                pivot.parent.left = pivot
            else:
                pivot.parent.right = pivot
        else:
            return pivot    # if pivot = none, pivot is root
            
        root.height = max(self.get_height(root.left), self.get_height(root.right)) + 1
        root.bf = self.get_height(root.left) - self.get_height(root.right)
        pivot.height = max(self.get_height(pivot.left), self.get_height(pivot.right)) + 1
        pivot.bf = self.get_height(pivot.left) - self.get_height(pivot.right)
        
        return pivot
    
    
    def rotate_left(self, root: AVLNode) -> AVLNode:

        pivot = root.right
        tmp = pivot.left

        pivot.left = root
        pivot.parent = root.parent
        root.parent = pivot

        root.right = tmp
        if tmp:  
            tmp.parent = root

        if pivot.parent:
            if pivot.parent.left == root:  
                pivot.parent.left = pivot  
            else:
                pivot.parent.right = pivot
                
        root.height = max(self.get_height(root.left), self.get_height(root.right)) + 1
        root.bf = self.get_height(root.left) - self.get_height(root.right)
        pivot.height = max(self.get_height(pivot.left), self.get_height(pivot.right)) + 1
        pivot.bf = self.get_height(pivot.left) - self.get_height(pivot.right)
        return pivot
    
    
    def get_min(self) -> int:
        current = self.root
        # print("Path: ", current.val, end = ' ')
        while current.left is not None:
            current = current.left
            # print(' -> ', current.val, end = ' ')
        return current.val
    

    def get_max(self) -> int:
        current = self.root
        # print("Path: ", current.val, end = ' ')
        while current.right is not None:
            current = current.right
            # print(' -> ', current.val, end = ' ')
        return current.val
    
    # same as get_min but return obj not value
    def min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current
        
    
    def delete(self, key):
        self.root = self._delete(self.root, key)


    def _delete(self, root, key):
        if root is None:
            return root
        
        if key < root.key:
            root.left = self._delete(root.left, key)
        elif key > root.key:
            root.right = self._delete(root.right, key)
        else:
            if root.left is None:       # if no left child, replace the deleted node with right child
                return root.right
            elif root.right is None:    # if no right child, -.-
                return root.left
            
            root.key = self.min_value_node(root.right).key      #if left and right child
            root.right = self._delete(root.right, root.key)     #find min value in right subtree and replace it with the deleted element
        
        return self.rebalance(root)    
    
    
    def inorder(self, root, vals=[]):
        if root.left is not None:
            self.inorder(root.left, vals)
        if root.val is not None:
            vals.append(root.val)
        if root.right is not None:
            self.inorder(root.right, vals)
        return vals
    
    
    def preorder(self, root, vals=[]):
        if root.val is not None:
            vals.append(root.val)
        if root.left is not None:
            self.preorder(root.left, vals)
        if root.right is not None:
            self.preorder(root.right, vals)
        return vals
    
    
    def postorder(self, root, vals=[]):
        if root.right is not None:
            self.postorder(root.right, vals)
        if root.left is not None:
            self.postorder(root.left, vals)
        if root.val is not None:
            vals.append(root.val)
        return vals
    
    
    def find_node_by_key(self, root, key):
        if root.val == key:
            return root
        elif root.val > key and root.left:
            return self.find_node_by_key(root.left, key)
        elif root.val < key and root.right:
            return self.find_node_by_key(root.right, key)
        else:
            return None 
        
        
    def subtree_preorder(self, root=None, start_node=None, vals=[]):
        if start_node is None:
            start_node = root
            
        vals.append(start_node.key)
        if start_node.left is not None:
            self.subtree_preorder(root = start_node.left, start_node = start_node.left, vals=vals)
        if start_node.right is not None:
            self.subtree_preorder(root = start_node.right, start_node = start_node.right, vals=vals)
        return vals
    
    
if __name__ == "__main__":
    
    size = 50000
    k = 2000
    elements = []

    
    creation_time = 0
    min_time = 0 
    inorder_time = 0
    
    for _ in range(10):
        
        AVL = AVLTree()
        elements = []
        for _ in range(size):
            elements.append(random.randint(1, k))
        
        # print("================================")
        # print("Initial values: ", elements)
        
        # print("================================")
        # print("After sorting: ")
        elements = sorted(elements)
        # print("Sorted elements: ", elements)
        
        print("================================")
        print("AVL visualization: ")
        
        t1 = time.perf_counter()
        for element in elements:
            AVL.insert(element)
        t2 = time.perf_counter()
        creation_time += t2 - t1

        # VISUALIZATION
        # display_tree_AVL(AVL.root)
        
        # MIN-MAX
        # print("================================")
        # print("\nMaximum value in AVL: ", AVL.get_max())
        
        print("================================")
        t1 = time.perf_counter()
        print("\nMinimum value in AVL: ", AVL.get_min())
        t2 = time.perf_counter()
        min_time += t2 - t1
        
        # DELETE NODE IMPLEMENTATION
        '''
        # n = 3
        s = [10, 5]
        print("================================")
        print("TREE VISUALIZATION AFTER NODE DELETION(S): ")
        for i in range(len(s)):
            AVL.delete(s[i])
        display_tree_AVL(AVL.root)
        print("================================")
        '''
        
        # IN-ORDER
        print("================================")
        t1 = time.perf_counter()
        in_order = AVL.inorder(AVL.root)
        t2 = time.perf_counter()
        inorder_time += t2 - t1
        # print("IN-ORDER TRAVERSE OF AVL: ", in_order)
        
        '''
        # PRE-ORDER
        print("================================")
        pre_order = AVL.preorder(AVL.root)
        print("PRE-ORDER TRAVERS OF AVL: ", pre_order)
        
        # POST-ORDER
        print("================================")
        post_order = AVL.postorder(AVL.root)
        print("POST-ORDER TRAVERSE OF AVL: ", post_order)
        
            # DELETION IN POST-ORDER:
        print("AVL visualization")
        for element in post_order:
            AVL.delete(element)
        display_tree_AVL(AVL.root)
        
        # PRE-ORDER STARTING FROM CERTAIN NODE
        print("================================")
        x_key = 13
        x_node = AVL.find_node_by_key(AVL.root, x_key)
        pre_order_subtree = AVL.subtree_preorder(AVL.root, start_node = x_node)
        print("AVL ELEMENTS IN PRE_ORDER STARTING FROM CERTAIN NODE: ", pre_order_subtree)
        '''
    
    print(f"{creation_time/10}\n{min_time/10}\n{inorder_time/10}")
