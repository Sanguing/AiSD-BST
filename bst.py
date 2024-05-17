from visualize import display_tree
import random
import time
import sys

sys.setrecursionlimit(10000)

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
        # print("Path: ", current.val, end = ' ')
        while current.left is not None:
            current = current.left
            # print(' -> ', current.val, end = ' ')
        return current.val


    def get_max(self) -> int:
        current = self
        # print("Path: ", current.val, end = ' ')
        while current.right is not None:
            current = current.right
            # print(' -> ', current.val, end = ' ')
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
        if vals is None:
            vals = []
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


def storeBSTNodes(root,nodes):

    if not root:
        return
     
    storeBSTNodes(root.left,nodes)
    nodes.append(root)
    storeBSTNodes(root.right,nodes)


def buildTreeUtil(nodes,start,end):
     
    if start>end:
        return None
 
    mid=(start+end)//2
    node=nodes[mid]
 
    node.left=buildTreeUtil(nodes,start,mid-1)
    node.right=buildTreeUtil(nodes,mid+1,end)
    return node
 
 
def buildTree(root):
     
    nodes=[]
    storeBSTNodes(root,nodes)
 
    n=len(nodes)
    return buildTreeUtil(nodes,0,n-1)


def preOrder(root):
    if not root:
        return
    print("{} ".format(root.val),end="")
    preOrder(root.left)
    preOrder(root.right)
    

if __name__ == '__main__':
    
    size = 25000
    k = 2000
    creation_time = 0
    min_time = 0 
    inorder_time = 0
    balancing_time = 0
    
    for _ in range(10):
        
        bst = BSTNode()
        values = []
        for _ in range(size):
            values.append(random.randint(1, k))
        
        values = sorted(values, reverse=True) 

            
        # print("================================")
        # print("Initial values: ", values)
        # print("================================")
        # print("Tree Visualization: ")
        
        t1 = time.perf_counter()
        for value in values:
            bst.insert(value)
        t2 = time.perf_counter()
        creation_time += t2 - t1
            
        # display_tree(bst)
        # print("================================")
        # print("\nMaximum value in BST: ", bst.get_max())
        # print("================================")
        t1 = time.perf_counter()
        print("\nMinimum value in BST: ", bst.get_min())
        t2 = time.perf_counter()
        min_time += t2 - t1
        # print("================================")
        
        #DELETE NODE IMPLEMENTATION
        # n = 3
        '''
        s = []
        
        for i in range(len(s)):
            bst.delete(s[i])
        
        print("TREE VISUALIZATION AFTER NODE DELETIONS(S): ")
        display_tree(bst)
        print("================================")
        '''
        
        # INORDER
        t1 = time.perf_counter()
        in_order = bst.inorder()
        t2 = time.perf_counter()
        inorder_time += t2 - t1
        
        '''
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
        
            # usuwanie element po elemencie w kolejności POSTORDER
        for a in post_order:
            bst.delete(a)
    
            
        display_tree(bst)
        print("================================")
        
        
        # PREORDER STARTING FROM CERTAIN NODE
        x_key = 14
        x_node = bst.find_node_by_key(x_key)
        pre_order_subtree = bst.subtree_preorder(start_node = x_node)
        print("BST ELEMENTS IN PRE_ORDER STARTING FROM CERTAIN NODE: ")
        print(pre_order_subtree)
        print("================================")
        # BALANCING BST
        print("PREORDER BEFORE BALANCING: ")
        print(pre_order)
        print("TREE DISPLAY:")
        display_tree(bst)
        '''
        
        t1 = time.perf_counter()
        root = buildTree(bst)
        t2 = time.perf_counter()
        balancing_time += t2 - t1
        # preOrder(root)
        # print()
        # display_tree(root)
        
    print(f"{creation_time/10}\n{min_time/10}\n{inorder_time/10}\n{balancing_time/10}")

