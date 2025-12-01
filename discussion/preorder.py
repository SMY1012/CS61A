def preorder(t):
    """Return a list of the entries in this tree in the order that they
    would be visited by a preorder traversal (see problem description).

    >>> numbers = tree(1, [tree(2), tree(3, [tree(4), tree(5)]), tree(6, [tree(7)])])
    >>> preorder(numbers)
    [1, 2, 3, 4, 5, 6, 7]
    >>> preorder(tree(2, [tree(4, [tree(6)])]))
    [2, 4, 6]
    """
    "*** YOUR CODE HERE ***"
    result = [label(t)]
    for b in branches(t):
        result += preorder(b)
    return result

def preorder2(t):
    branch_sum =sum( [preorder2(b) for b in branches(t)],[])
    return [label(t)] + branch_sum
# 官方解法
def preorder(t):
    child_order = []
    for b in branches(b):
        child_order +=   preorder(b)
    return [label(t)] + child_order