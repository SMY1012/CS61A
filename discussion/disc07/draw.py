def draw(hand, positions):
    """Remove and return the items at positions from hand.

    >>> hand = ['A', 'K', 'Q', 'J', 10, 9]
    >>> draw(hand, [2, 1, 4])
    ['K', 'Q', 10]
    >>> hand
    ['A', 'J', 9]
    """
    return list(reversed( [hand.pop(i) for i in reversed(sorted(positions))] ))
hand = ['A', 'K', 'Q', 'J', 10, 9]
print(draw(hand, [2, 1, 4]))
print(hand)
# pop方法pop指定i索引的元素, 不会改变i前面元素的索引 ,只会改变后面元素的索引
# 本题主要是要保持手牌hand相对顺序不变,然后删去指定索引的元素
#同时是直接对hand本身直接进行修改
# 将pop后的元素放进列表里之后再reverse 即可保持其在手牌中的顺序
