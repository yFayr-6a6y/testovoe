#!/usr/bin/env python3
"""Measure sequential download performance for a URL."""

import argparse
import time
from urllib.error import URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

REQUEST_COUNT = 10
CHUNK_SIZE = 64 * 1024
TIMEOUT_SECONDS = 60


def measure(url):
    total_bytes = 0
    request_times = []
    started = time.perf_counter()

    for request_number in range(1, REQUEST_COUNT + 1):
        request = Request(url, headers={"User-Agent": "download-speed-check/1.0"})
        request_started = time.perf_counter()
        request_bytes = 0

        with urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            while chunk := response.read(CHUNK_SIZE):
                request_bytes += len(chunk)

        request_times.append(time.perf_counter() - request_started)
        total_bytes += request_bytes
        print(f"Запрос {request_number}/{REQUEST_COUNT}: {request_bytes} байт")

    total_time = time.perf_counter() - started
    average_time = sum(request_times) / REQUEST_COUNT
    speed_mb_s = total_bytes / total_time / 1_000_000

    print(f"\nСреднее время запроса: {average_time:.3f} с")
    print(f"Всего скачано: {total_bytes} байт")
    print(f"Скорость скачивания: {speed_mb_s:.3f} MB/s")


def main():
    parser = argparse.ArgumentParser(
        description="Последовательно скачивает URL 10 раз и измеряет скорость."
    )
    parser.add_argument("url", help="Адрес ресурса (http:// или https://)")
    args = parser.parse_args()

    if urlparse(args.url).scheme not in ("http", "https"):
        parser.error("адрес должен начинаться с http:// или https://")

    try:
        measure(args.url)
    except (URLError, TimeoutError, OSError) as error:
        parser.error(f"не удалось выполнить запрос: {error}")


if __name__ == "__main__":
    main()
