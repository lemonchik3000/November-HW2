import os
import sys
import subprocess
import hashlib
import pytest

# Список правильных хэшей SHA-256 для 5 больших тестов по 1000 строк
CORRECT_HASHES = {
    1042: '36b0207bd8d835af78dc50d39384e7e0c2953dbdb04ca450d856e47da364c074',
    1041: '6879e670475cbd78ad8dbf993af4d7b678e0e8d2a1d545cea66bef181f8091e3',
    1040: '86e50149658661312a9e0b35558d84f6c6d3da797f552a9657fe0558ca40cdef',
    1038: 'd4735e3a265e16eee03f59718b9b5d03019c07d8b6c51f90da3a666eec13ab35',
    1037: '768b84ef05f655d57fe22d488451f075365f6cd18a13073466aa826cc0ebdbfb',
}

# Карта соответствия порядковых номеров задач (1..5) реальным ID ОГЭ и путям к скриптам
TASKS = {
    1: {"oge_id": 1042, "script": "task-1/task1.py"},
    2: {"oge_id": 1041, "script": "task-2/task2.py"},
    3: {"oge_id": 1040, "script": "task-3/task3.py"},
    4: {"oge_id": 1038, "script": "task-4/task4.py"},
    5: {"oge_id": 1037, "script": "task-5/task5.py"},
}

@pytest.mark.parametrize("task_id", [1, 2, 3, 4, 5])
def test_oge_tasks(task_id):
    oge_id = TASKS[task_id]["oge_id"]
    script_name = TASKS[task_id]["script"]
    input_file = f"tests/data/input_{oge_id}.txt"

    # 1. Проверяем, существует ли файл скрипта ученика
    assert os.path.exists(script_name), f"❌ Файл {script_name} не найден!"

    # 2. Проверяем, что открытый файл с тестом на 1000 строк на месте
    assert os.path.exists(input_file), f"❌ Системная ошибка: файл теста {input_file} не найден!"

    # 3. Читаем тест и передаем его в stdin скрипта ученика
    with open(input_file, "r", encoding="utf-8") as f:
        input_data = f.read()

    result = subprocess.run(
        [sys.executable, script_name],
        input=input_data,
        capture_output=True,
        text=True,
        timeout=5  # Защита от бесконечных циклов у детей
    )

    # Проверяем, что программа завершилась без синтаксических и рантайм ошибок
    assert result.returncode == 0, f"❌ Ошибка выполнения {script_name}:\n{result.stderr}"

    student_output = result.stdout.strip()

    # Проверяем, что программа хоть что-то вывела
    assert student_output != "", f"❌ Скрипт {script_name} ничего не вывел в консоль!"

    # 4. Хэшируем вывод ученика
    student_hash = hashlib.sha256(student_output.encode()).hexdigest()

    # 5. Сверяем хэши с вашими эталонами по oge_id
    assert student_hash == CORRECT_HASHES[oge_id], (
        f"❌ Неверный ответ в задаче №{task_id} ({script_name}).\n"
    )
