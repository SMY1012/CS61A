def partition_gen(n, m):
    """Yield the partitions of n using parts up to size m.

    >>> for partition in sorted(partition_gen(6, 4)):
    ...     print(partition)
    1 + 1 + 1 + 1 + 1 + 1
    1 + 1 + 1 + 1 + 2
    1 + 1 + 1 + 3
    1 + 1 + 2 + 2
    1 + 1 + 4
    1 + 2 + 3
    2 + 2 + 2
    2 + 4
    3 + 3
    """
    assert n > 0 and m > 0
    if n == m:
        yield str(n)
    if n - m > 0:
        "*** YOUR CODE HERE ***"
        for p in partition_gen (n - m,m):
            yield p + '+' + str(m)
    if m > 1:
        yield from partition_gen(n,m - 1)
       
        "*** YOUR CODE HERE ***"
for partition in sorted(partition_gen(6, 4)):
    print(partition)
#  partition 返回的是一个generator 所以不能直接 str(m)+ 递归情况 
# 首先遍历 所有的至少包含一个m的情况 
# 然后 向上一层返回所有的 (yield from) partition_gen(n, m - 1) 供for 循环来遍历