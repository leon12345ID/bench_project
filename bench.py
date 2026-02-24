import sys
from concurrent.futures import ThreadPoolExecutor, as_completed

from cli.parser import parse_args
from core.http_bench import benchmark_host
from utils.validators import validate_url
from utils.file_reader import read_hosts_from_file


def print_stats(stats_list, output_file=None):
    """Красивый вывод статистики в консоль или файл"""
    lines = []
    lines.append("\n" + "=" * 60)
    lines.append("HTTP BENCHMARK RESULTS")
    lines.append("=" * 60)

    for stats in stats_list:
        lines.append(f"\nHost: {stats['host']}")
        lines.append(f"  Success: {stats['success']}")
        lines.append(f"  Failed (4xx/5xx): {stats['failed']}")
        lines.append(f"  Errors (timeout/connection): {stats['errors']}")

        if stats['times']:
            lines.append(f"  Min time: {stats['min']}s")
            lines.append(f"  Max time: {stats['max']}s")
            lines.append(f"  Avg time: {stats['avg']}s")
        else:
            lines.append("  No successful requests")

    lines.append("\n" + "=" * 60)

    output = "\n".join(lines)

    if output_file:
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(output)
            print(f"\nResults saved to {output_file}")
        except Exception as e:
            print(f"Error writing to file {output_file}: {e}")
            sys.exit(1)
    else:
        print(output)


def main():
    # 1. Получаем аргументы
    args = parse_args()

    # 2. Получаем список хостов (из -H или из файла)
    if args.hosts:
        hosts = [h.strip() for h in args.hosts.split(",")]
    else:
        hosts = read_hosts_from_file(args.file)

    # 3. Валидация хостов
    invalid_hosts = [h for h in hosts if not validate_url(h)]
    if invalid_hosts:
        print(f"Invalid host format (must be https://...): {invalid_hosts}")
        sys.exit(1)

    print(f"\nTesting {len(hosts)} host(s)")
    print(f"Requests per host: {args.count}")
    print("Starting...\n")

    # 4. Конкурентный запуск запросов
    all_stats = []

    with ThreadPoolExecutor(max_workers=5) as executor:
        # Запускаем все задачи
        future_to_host = {
            executor.submit(benchmark_host, host, args.count): host
            for host in hosts
        }

        # Собираем результаты по мере готовности
        for future in as_completed(future_to_host):
            host = future_to_host[future]
            try:
                stats = future.result()
                all_stats.append(stats)
                print(f"  ✅ {host} completed")
            except Exception as e:
                print(f"  ❌ {host} failed: {e}")

    # 5. Выводим результаты
    print_stats(all_stats, args.output)


if __name__ == "__main__":
    main()