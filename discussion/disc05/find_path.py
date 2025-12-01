def find_path(t, x):
    """
    >>> t2 = tree(5, [tree(6), tree(7)])
    >>> t1 = tree(3, [tree(4), t2])
    >>> find_path(t1, 5)
    [3, 5]
    >>> find_path(t1, 4)
    [3, 4]
    >>> find_path(t1, 6)
    [3, 5, 6]
    >>> find_path(t2, 6)
    [5, 6]
    >>> print(find_path(t1, 2))
    None
    """
    if label(t) == x:
        return [t]
    for i in branches(t):
        path = find_path(i,x)
        if path:
            return [label(t)] +  path #只有当最后一层树是x时 才会返回列表 并加上 其树根标签 最后返回 部分路径
    return None
