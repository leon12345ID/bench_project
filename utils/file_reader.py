import sys


def read_hosts_from_file(filename):
    """
    Читает список хостов из файла (по одному на строку).
    Пустые строки и комментарии (#) игнорируются.
    """
    hosts = []
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    hosts.append(line)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file '{filename}': {e}")
        sys.exit(1)

    if not hosts:
        print(f"Error: No valid hosts found in '{filename}'")
        sys.exit(1)

    return hosts