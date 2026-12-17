# Collections: Counter, defaultDict, deque, ChainMap
# namedtuple() y OrderedDict se han quedado obsoletas, no se usan.
# UserDict, UserList, UserString avanzadas


# Counter ----> es un diccionario de conteo que me da el conteo de un iterable

from collections import Counter

l = ["red", "blue", "red", "green", "blue", "blue"]
c = Counter(l)

print(c)



d = {
    "python": ["joaquin", "ana", "pedro"],  # 3
    "javascript": ["tomas"],  # 1
    "sql": []  # 0
}
l = [
    {"nombre": "joaquin", "lenguaje": "python"},
    {"nombre": "ana", "lenguaje": "python"},
    {"nombre": "pedro", "lenguaje": "python"},
    {"nombre": "tomas", "lenguaje": "javascript"},
]

co = Counter(persona["lenguaje"] for persona in l)
print(co)



compras = {
    "dia_1": [
        {"_id": 1, "item": 87623},
        {"_id": 2, "item": 87800},
        {"_id": 3, "item": 87623},
        {"_id": 4, "item": 87800},
        {"_id": 5, "item": 87623},
        {"_id": 6, "item": 666},
        {"_id": 7, "item": 1},
        {"_id": 8, "item": 87623},
    ],
    "dia_2": [
        {"_id": 1, "item": 87623},
        {"_id": 2, "item": 87800},
        {"_id": 3, "item": 87500},
        {"_id": 4, "item": 87500},
        {"_id": 5, "item": 87500},
        {"_id": 6, "item": 12},
        {"_id": 7, "item": 2},
        {"_id": 8, "item": 87623},
    ],
    "dia_3": [
        {"_id": 1, "item": 5678},
        {"_id": 2, "item": 87800},
        {"_id": 3, "item": 123},
        {"_id": 4, "item": 123},
        {"_id": 5, "item": 87623},
        {"_id": 6, "item": 400},
        {"_id": 7, "item": 1},
        {"_id": 8, "item": 87623},
    ]
}

conteo_1 = Counter(dia["item"] for dia in compras["dia_1"])
conteo_2 = Counter(dia["item"] for dia in compras["dia_2"])
conteo_3 = Counter(dia["item"] for dia in compras["dia_3"])

print(conteo_1)