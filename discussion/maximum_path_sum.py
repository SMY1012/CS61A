def max_path_sum(t):
    """Return the maximum path sum of the tree.
    >>> t = tree(1, [tree(5, [tree(1), tree(3)]), tree(10)])
    >>> max_path_sum(t)
    11
    """
    "*** YOUR CODE HERE ***"
    if is_leaf(t ):
        return label(t)
    else:
        path_sum = [ max_path_sum(b) for b in branches(t)]

        return max(path_sum) + label(t)
t = tree(1, [tree(5, [tree(1), tree(3)]), tree(10)])
print(max_path_sum(t))

# g官方解法
def max_path_sum(t):
    if is_leaf(t):
        return label(t)
    highest_sum = 0
    for b in branches(t):
        highest_sum = max(max_path_sum(b) ,highest_sum)#深度优先递归到最后然后由下面的值返回.然后遍历分支,找出最大值
    return label(t) + highest_sum
# 列表推导式
def max_path_sum(t):
    if ls_leaf(t):
        return label(t)
    else:
        return label(t) + max([max_path_sum(b) for b in branches(t)])