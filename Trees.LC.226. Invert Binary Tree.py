class TreeNode:
    def invertTree(self, root: TreeNode | None)-> TreeNode | None:
        if not root :
            return None
        root.left,root.right = root.right, root.left
        self.invertTree (root.left)
        self.invertTree (root.right)
        return root

    #Approach:I will solve this using a top-down Recursive DFS approach. At any given node, we first swap its left and right child pointers. Then, we recursively call the same invert function on both the left and right subtrees until we hit the base case of a null node."
    # Time And Space complexity:  Time Complexity O(N) hai kyunki hum har node ko ek baar visit karke swap karte hain. Space Complexity recursion stack ke liye O(H) hai, jo skewed tree mein worst case O(N) ho sakti hai.)

