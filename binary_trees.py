
# Binary Trees - Depth and Ancestors

# Create a Binary Tree Node
class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# PROBLEM 1: Maximum Depth of Binary Tree
def max_depth(root):
    if root is None:
        return 0

    left_depth = max_depth(root.left)
    right_depth = max_depth(root.right)

    return 1 + max(left_depth, right_depth)


# PROBLEM 2: Lowest Common Ancestor of a BST
def lowest_common_ancestor(root, p, q):
    if root is None:
        return None

    if p.value < root.value and q.value < root.value:
        return lowest_common_ancestor(root.left, p, q)

    if p.value > root.value and q.value > root.value:
        return lowest_common_ancestor(root.right, p, q)

    return root


# TESTING BOTH PROBLEMS

# Build the Binary Search Tree
root = TreeNode(6)
root.left = TreeNode(2)
root.right = TreeNode(8)

root.left.left = TreeNode(0)
root.left.right = TreeNode(4)

root.right.left = TreeNode(7)
root.right.right = TreeNode(9)

root.left.right.left = TreeNode(3)
root.left.right.right = TreeNode(5)


# Test Problem 1
print("=== Maximum Depth of Binary Tree ===")

depth = max_depth(root)

print("Maximum depth:", depth)


# Test Problem 2
print("\n=== Lowest Common Ancestor ===")

p = root.left
q = root.right

ancestor = lowest_common_ancestor(root, p, q)

print("Node 1:", p.value)
print("Node 2:", q.value)
print("Lowest Common Ancestor:", ancestor.value)


# Another LCA test
p = root.left
q = root.left.right

ancestor = lowest_common_ancestor(root, p, q)

print("\nNode 1:", p.value)
print("Node 2:", q.value)
print("Lowest Common Ancestor:", ancestor.value)
