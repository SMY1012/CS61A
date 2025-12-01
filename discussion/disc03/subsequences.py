def insert_into_all(item, nested_list):
    """Return a new list consisting of all the lists in nested_list,
    but with item added to the front of each. You can assume that
    nested_list is a list of lists.

    >>> nl = [[], [1, 2], [3]]
    >>> insert_into_all(0, nl)
    [[0], [0, 1, 2], [0, 3]]
    """
    "*** YOUR CODE HERE ***"
    for i in range(len(nested_list)):
        nested_list[i].insert(0, item)
    return nested_list


def subseqs(s):
    """Return a nested list (a list of lists) of all subsequences of S.
    The subsequences can appear in any order. You can assume S is a list.

    >>> seqs = subseqs([1, 2, 3])
    >>> sorted(seqs)
    [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
    >>> subseqs([])
    [[]]
    """
    if s == []:
        return [[]]
    else:
        rest_seq_without_first = subseqs(s[1:])
        cpy = [sublist [:]for sublist in rest_seq_without_first]
        return insert_into_all(s[0], cpy) + rest_seq_without_first


seqs = subseqs([1, 2, 3])
"""
关键的一点,将原问题拆分成更小的问题,分情况(包不包含第一个元素)
以及对于列表的创建副本,如果单独将列表作为值赋给其他变量,二者还是同一个对象的不同名字罢了
理解 [sublist [:]for sublist in rest_seq_without_first]
将除了第一个的剩余列表作为迭代对象 赋值给 sublist  通过第一个sublist[:] 得到每一个可迭代对象的每一个元素(列表)副本
"""

#一种没有副作用的写法
def insert_into_all(item, nested_list):
    """Return a new list consisting of all the lists in nested_list,
    but with item added to the front of each. You can assume that
    nested_list is a list of lists.

    >>> nl = [[], [1, 2], [3]]
    >>> insert_into_all(0, nl)
    [[0], [0, 1, 2], [0, 3]]
    """
    return [[item] + lst for lst in nested_list] #直接用列表推导式生成新的列表 不会对传入的列表产生影响

def subseqs(s):
    """Return a nested list (a list of lists) of all subsequences of S.
    The subsequences can appear in any order. You can assume S is a list.

    >>> seqs = subseqs([1, 2, 3])
    >>> sorted(seqs)
    [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
    >>> subseqs([])
    [[]]
    """
    if not s:
        return [[]]
    else:
        subset = subseqs(s[1:])
        return insert_into_all(s[0], subset) + subset