"""CLI интерпретатора УВМ."""

import argparse
import json
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from interpreter import UVM, MEM_SIZE


def build_argparser():
    """Создаёт парсер аргументов командной строки."""
    ap = argparse.ArgumentParser()
    ap.add_argument('input')
    ap.add_argument('dump')
    ap.add_argument(
        '--range',
        default=f'0:{MEM_SIZE}',
        help='диапазон адресов вида lo:hi',
    )
    return ap


def parse_range(text):
    """Разбирает строку 'lo:hi' в пару целых."""
    lo_s, hi_s = text.split(':', 1)
    return int(lo_s), int(hi_s)


def main():
    """Точка входа интерпретатора."""
    args = build_argparser().parse_args()
    lo, hi = parse_range(args.range)

    with open(args.input, 'rb') as f:
        code = f.read()

    vm = UVM(code)
    vm.run()

    with open(args.dump, 'w', encoding='utf-8') as f:
        json.dump(vm.dump(lo, hi), f, indent=2)
    print(f"Дамп записан в {args.dump}")


if __name__ == '__main__':
    main()