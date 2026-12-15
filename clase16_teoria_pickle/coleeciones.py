# Collections: Counter, defaultDict, deque, ChainMap
# namedtuple() y OrderedDict se han quedado obsoletas, no se usan.
# UserDict, UserList, UserString avanzadas


# Counter ----> es un diccionario de conteo que me da el conteo de un iterable

from collections import Counter

l = ["red", "blue", "red", "green", "blue", "blue"]
c = Counter(l)

print(c)


28:07 del video 23_11