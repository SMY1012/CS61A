def happy_givers(gifts):
    """
    >>> gift_recipients = {
    ...     "Alice": "Eve", # Alice gave a gift to Eve
    ...     "Bob": "Finn",
    ...     "Christina": "Alice",
    ...     "David": "Gina", # Gina is not a key because she didn't give anyone a gift
    ...     "Eve": "Alice",
    ...     "Finn": "Bob",
    ... }
    >>> list(sorted(happy_givers(gift_recipients))) # Order does not matter
    ['Alice', 'Bob', 'Eve', 'Finn']
    """
    "*** YOUR CODE HERE ***"
    result = []
    for x , y in gifts.items():
        if (x,y) in gifts.items() and (y,x ) in gifts.items():
            result.append(x)
    return result
gift_recipients = {
     "Alice": "Eve", # Alice gave a gift to Eve
     "Bob": "Finn",
     "Christina": "Alice",
     "David": "Gina", # Gina is not a key because she didn't give anyone a gift
        "Eve": "Alice",
     "Finn": "Bob",
     }
print(list(sorted(happy_givers(gift_recipients))))

""" 
python 中的字典的items()方法以元组tuple形式返回所有键值对
"""

#一个更好的版本
def happy_givers2(gifts):
    result = []
    for giver,receiver in gifts.items():
        if receiver in gifts and gifts[receiver] == giver:
            result.append(receiver)
    return result

print(list(sorted(happy_givers2(gift_recipients))))

# 列表推导式
def happy_givers3(gifts):
    return [giver for giver, receiver in gifts.items() if receiver in gifts and gifts[receiver] == giver]

print(list(sorted(happy_givers3(gift_recipients))))