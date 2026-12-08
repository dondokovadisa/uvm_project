"""Описание системы команд УВМ (вариант №7)."""

OPS = {
    'load': {
        'A': 231,
        'fields': [('B', 11), ('C', 17)],
        'size': 5,
    },
    'read': {
        'A': 82,
        'fields': [('B', 11), ('C', 11)],
        'size': 4,
    },
    'write': {
        'A': 97,
        'fields': [('B', 15), ('C', 11), ('D', 11)],
        'size': 6,
    },
    'bitrev': {
        'A': 218,
        'fields': [('B', 11), ('C', 11), ('D', 15)],
        'size': 6,
    },
}

OP_BY_CODE = {spec['A']: name for name, spec in OPS.items()}