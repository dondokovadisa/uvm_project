"""CLI ассемблера УВМ."""

import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from asm_parser import parse
from encoder import pack


def build_argparser():
    """Создаёт парсер аргументов командной строки."""
    ap = argparse.ArgumentParser()
    ap.add_argument('input')
    ap.add_argument('output')
    ap.add_argument('--test', action='store_true')
    return ap


def print_program(program):
    """Печатает внутреннее представление программы."""
    for cmd in program:
        fields = ', '.join(
            f"{k}={v}" for k, v in cmd.items() if k != 'op'
        )
        print(f"{cmd['op']}: {fields}")


def print_bytes(data):
    """Печатает байты в hex-формате."""
    hex_bytes = ' '.join(f"{b:02X}" for b in data)
    print(f"Байты: {hex_bytes}")


def assemble(program):
    """Упаковывает список команд в общий поток байт."""
    return b''.join(pack(cmd) for cmd in program)


def main():
    """Точка входа ассемблера."""
    args = build_argparser().parse_args()
    with open(args.input, encoding='utf-8') as f:
        text = f.read()
    program = parse(text)

    if args.test:
        print_program(program)

    binary = assemble(program)
    with open(args.output, 'wb') as f:
        f.write(binary)

    print(f"Скомпилировано команд: {len(program)}")
    if args.test:
        print_bytes(binary)


if __name__ == '__main__':
    main()