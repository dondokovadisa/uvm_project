# Учебная виртуальная машина (Вариант №7)

## Язык ассемблера
- `load B, C` — загрузка константы C по адресу B.
- `read B, C` — двойное разыменование: `data[C] = data[data[B]]`.
- `write B, C, D` — запись значения из C по адресу `data[D] + B`.
- `bitrev B, C, D` — переворот бит значения по адресу `data[B] + D`,
  результат по адресу `data[C]`.
- Комментарии начинаются с `;`.

## Запуск
Ассемблер: `python src/main_asm.py tests/test_spec.asm out.bin --test`
Интерпретатор: `python src/main_interp.py out.bin dump.json --range 0:4096`