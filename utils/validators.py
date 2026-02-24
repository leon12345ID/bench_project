import re

def validate_url(url):
    """
    Проверяет, что URL начинается с https:// и выглядит как адрес.
    Возвращает True/False.
    """
    pattern = r'^https://[a-zA-Z0-9\-\.]+\.[a-zA-Z]{2,}(/.*)?$'
    return re.match(pattern, url) is not None