import requests
import time
from requests.exceptions import RequestException


def make_request(url):
    """
    Выполняет HTTP GET запрос к указанному URL и возвращает результат.

    Args:
        url (str): Полный URL для запроса (например, https://ya.ru)

    Returns:
        dict: Словарь с результатами запроса:
            - 'success': bool (успех или нет)
            - 'status_code': int или None
            - 'time': float (время в секундах) или None
            - 'error_type': str ('http_error', 'connection_error', 'timeout', или None)
    """
    result = {
        'success': False,
        'status_code': None,
        'time': None,
        'error_type': None
    }

    try:
        # Засекаем время начала
        start_time = time.time()

        # Выполняем GET запрос с таймаутом 5 секунд
        response = requests.get(url, timeout=5)

        # Считаем время выполнения
        elapsed = time.time() - start_time
        result['time'] = round(elapsed, 3)
        result['status_code'] = response.status_code

        # Проверяем статус ответа
        if response.status_code < 400:
            result['success'] = True
        else:
            result['error_type'] = 'http_error'  # 4xx или 5xx

    except requests.exceptions.Timeout:
        result['error_type'] = 'timeout'
    except requests.exceptions.ConnectionError:
        result['error_type'] = 'connection_error'
    except RequestException as e:
        # Любая другая ошибка requests
        result['error_type'] = 'other'

    return result


def benchmark_host(url, count=1):
    """
    Выполняет несколько запросов к одному хосту и собирает статистику.

    Args:
        url (str): URL хоста
        count (int): Количество запросов

    Returns:
        dict: Статистика по хосту
    """
    stats = {
        'host': url,
        'success': 0,
        'failed': 0,  # 4xx или 5xx
        'errors': 0,  # таймауты, ошибки соединения
        'times': []  # список всех успешных времён
    }

    for i in range(count):
        result = make_request(url)

        if result['success']:
            stats['success'] += 1
            stats['times'].append(result['time'])
        elif result['error_type'] == 'http_error':
            stats['failed'] += 1
        else:
            stats['errors'] += 1

    # Вычисляем min/max/avg если есть успешные запросы
    if stats['times']:
        stats['min'] = min(stats['times'])
        stats['max'] = max(stats['times'])
        stats['avg'] = round(sum(stats['times']) / len(stats['times']), 3)
    else:
        stats['min'] = stats['max'] = stats['avg'] = None

    return stats