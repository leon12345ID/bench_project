import argparse


def positive_int(value):
    ivalue = int(value)
    if ivalue <= 0:
        raise argparse.ArgumentTypeError(f"{value} must be > 0")
    return ivalue


def parse_args():
    parser = argparse.ArgumentParser(description="HTTP server benchmark tool")

    # Группа для источника хостов: либо -H, либо -F (но не оба)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("-H", "--hosts", help="Comma-separated list of hosts (e.g. https://ya.ru,https://google.com)")
    group.add_argument("-F", "--file", help="File with list of hosts (one per line)")

    parser.add_argument("-C", "--count", type=positive_int, default=1, help="Number of requests per host (default: 1)")
    parser.add_argument("-O", "--output", help="Output file (if not specified, prints to console)")

    return parser.parse_args()