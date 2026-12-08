@echo off
REM Скрипт запуска для Windows

echo === Сборка тестовой задачи ===
py src\main_asm.py tests\test_task.asm task.bin

echo.
echo === Выполнение программы ===
py src\main_interp.py task.bin task_dump.json --range 0:300

echo.
echo === Готово! Дамп сохранен в task_dump.json ===
pause