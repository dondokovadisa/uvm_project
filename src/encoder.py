"""Упаковка и распаковка команд УВМ в байты."""

from isa import OPS, OP_BY_CODE


def _mask(nbits):
    """Возвращает маску из nbits младших единичных бит."""
    return (1 << nbits) - 1


def pack(cmd):
    """Упаковывает одну команду в байты."""
    spec = OPS[cmd['op']]
    value = cmd['A']
    shift = 8
    for fname, nbits in spec['fields']:
        value |= cmd[fname] << shift
        shift += nbits
    return value.to_bytes(spec['size'], 'little')


def unpack(data):
    """Распаковывает байты в словарь команды."""
    if not data or data[0] not in OP_BY_CODE:
        raise ValueError(f"неизвестный код команды: {data[0]:#x}")
    op = OP_BY_CODE[data[0]]
    spec = OPS[op]
    value = int.from_bytes(data[:spec['size']], 'little')
    cmd = {'op': op, 'A': value & 0xFF}
    shift = 8
    for fname, nbits in spec['fields']:
        cmd[fname] = (value >> shift) & _mask(nbits)
        shift += nbits
    return cmd