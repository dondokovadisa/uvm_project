"""Интерпретатор учебной виртуальной машины."""

from encoder import unpack
from isa import OPS

MEM_SIZE = 4096
WORD_BITS = 32


def bitrev(value, bits=WORD_BITS):
    """Переворачивает порядок бит числа."""
    result = 0
    for _ in range(bits):
        result = (result << 1) | (value & 1)
        value >>= 1
    return result


class UVM:
    """Виртуальная машина с раздельной памятью."""

    def __init__(self, code):
        """Инициализирует память команд и обнуляет данные."""
        self.code = code
        self.pc = 0
        self.data = [0] * MEM_SIZE

    def _exec_load(self, cmd):
        """Кладёт константу C в ячейку B."""
        self.data[cmd['B']] = cmd['C']

    def _exec_read(self, cmd):
        """Читает по двойному разыменованию в ячейку C."""
        addr = self.data[cmd['B']]
        self.data[cmd['C']] = self.data[addr]

    def _exec_write(self, cmd):
        """Пишет значение из C по адресу base + смещение."""
        value = self.data[cmd['C']]
        base = self.data[cmd['D']]
        self.data[base + cmd['B']] = value

    def _exec_bitrev(self, cmd):
        """Применяет bitrev к ячейке по адресу B + смещение."""
        src = self.data[cmd['B']] + cmd['D']
        dst = self.data[cmd['C']]
        self.data[dst] = bitrev(self.data[src])

    def _get_handlers(self):
        """Возвращает таблицу обработчиков команд."""
        return {
            'load': self._exec_load,
            'read': self._exec_read,
            'write': self._exec_write,
            'bitrev': self._exec_bitrev,
        }

    def step(self):
        """Выполняет одну команду и сдвигает счётчик."""
        cmd = unpack(self.code[self.pc:])
        handler = self._get_handlers()[cmd['op']]
        handler(cmd)
        self.pc += OPS[cmd['op']]['size']

    def run(self):
        """Выполняет программу до конца памяти команд."""
        while self.pc < len(self.code):
            self.step()

    def dump(self, lo, hi):
        """Возвращает непустые ячейки памяти в диапазоне."""
        return {
            str(i): self.data[i]
            for i in range(lo, hi)
            if self.data[i] != 0
        }