class TreeNode:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root :
            return 0
        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)
        return 1 +max(left_depth, right_depth)

# Approach:Kyunki trees naturally recursive hote hain, isse solve karne ka sabse clean tarika DFS hai. Kisi bhi node ki maximum depth, uske left aur right subtree ki maximum depth mein 1 jod kar milegi. Base case mein jab node null hoga, hum 0 return karenge.)
#Time And Space Complexity:Kyunki hum har node ko sirf ek baar visit karte hain, Time Complexity O(N) hogi. Space Complexity recursion stack ki wajah se O(H) hogi, jahan H tree ki height hai. Skewed tree mein yeh O(N) aur balanced tree mein O(log N) hogi.)