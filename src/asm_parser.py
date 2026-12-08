"""Парсер текстового языка ассемблера УВМ."""

import re
from isa import OPS

COMMENT_CHAR = ';'
SPLIT_RE = re.compile(r'[\s,]+')


def _strip_comment(raw_line):
    """Убирает комментарий и пробелы по краям строки."""
    return raw_line.split(COMMENT_CHAR, 1)[0].strip()


def _tokenize(line, lineno):
    """Разбивает строку на мнемонику и аргументы."""
    parts = SPLIT_RE.split(line)
    op = parts[0].lower()
    if op not in OPS:
        raise ValueError(f"строка {lineno}: неизвестная команда '{op}'")
    try:
        args = [int(x) for x in parts[1:]]
    except ValueError as exc:
        raise ValueError(
            f"строка {lineno}: аргумент не является числом"
        ) from exc
    return op, args


def _make_command(op, args, lineno):
    """Собирает словарь команды из мнемоники и аргументов."""
    spec = OPS[op]
    expected = len(spec['fields'])
    if len(args) != expected:
        raise ValueError(
            f"строка {lineno}: ожидалось {expected} аргументов"
        )
    cmd = {'op': op, 'A': spec['A']}
    for (fname, _nbits), value in zip(spec['fields'], args):
        cmd[fname] = value
    return cmd


def parse(text):
    """Преобразует текст программы в список команд."""
    program = []
    for lineno, raw in enumerate(text.splitlines(), 1):
        line = _strip_comment(raw)
        if not line:
            continue
        op, args = _tokenize(line, lineno)
        program.append(_make_command(op, args, lineno))
    return program