# HTTP Benchmark Tool

Консольная утилита для тестирования доступности HTTP-серверов. Замеряет время ответа, считает успешные/ошибочные запросы и выдаёт статистику.

## Установка

1. Клонируй репозиторий:
   git clone https://github.com/leon12345ID/bench_project.git
   cd bench_project

2. Создай виртуальное окружение (рекомендуется):
   python -m venv .venv
   .venv\Scripts\activate  # для Windows

3. Установи зависимости:
   pip install -r requirements.txt

## Использование

### Базовый запуск
python bench.py -H https://ya.ru,https://google.com -C 5

### Чтение хостов из файла
Создай файл hosts.txt:
https://ya.ru
https://google.com
https://github.com

Запусти:
python bench.py -F hosts.txt -C 3

### Сохранение результата в файл
python bench.py -H https://ya.ru -C 5 -O results.txt

### Справка по аргументам
python bench.py -h

## Аргументы командной строки

-H / --hosts   Список хостов через запятую (например, https://ya.ru,https://google.com)
-C / --count   Количество запросов к каждому хосту (по умолчанию 1)
-F / --file    Файл со списком хостов (по одному на строку)
-O / --output  Файл для сохранения результата (если не указан — вывод в консоль)

## Пример вывода

============================================================
HTTP BENCHMARK RESULTS
============================================================

Host: https://ya.ru
  Success: 5
  Failed (4xx/5xx): 0
  Errors (timeout/connection): 0
  Min time: 0.123s
  Max time: 0.145s
  Avg time: 0.134s

Host: https://google.com
  Success: 5
  Failed (4xx/5xx): 0
  Errors (timeout/connection): 0
  Min time: 0.234s
  Max time: 0.267s
  Avg time: 0.251s

============================================================

## Конкурентность

Запросы выполняются параллельно с использованием ThreadPoolExecutor (до 5 потоков одновременно). Это ускоряет тестирование при большом количестве хостов.

## Требования

Python 3.7+
requests

## Лицензия


MIT
