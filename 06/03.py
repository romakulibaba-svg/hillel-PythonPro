import math
import multiprocessing
import sys
import time


def split_range(n, parts):
    if n < 0:
        raise ValueError("Факторіал визначений лише для невід'ємних чисел")
    if n <= 1:
        return []
    if parts <= 0:
        raise ValueError("Кількість частин має бути більшою за 0")

    parts = min(parts, n)
    ranges = []
    start = 1

    for i in range(parts):
        if i == parts - 1:
            end = n
        else:
            end = start + (n // parts) - 1
        ranges.append((start, end))
        start = end + 1

    return ranges


def multiply_range(start, end):
    result = 1
    for i in range(start, end + 1):
        result *= i
    return result


def run_sequential(n):
    if n < 0:
        raise ValueError("Факторіал визначений лише для невід'ємних чисел")

    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def run_multiprocessing(n, parts):
    ranges = split_range(n, parts)
    if not ranges:
        return 1

    with multiprocessing.Pool(processes=len(ranges)) as pool:
        partial_results = pool.starmap(multiply_range, ranges)

    return math.prod(partial_results)


def format_factorial_preview(value):
    if value <= 1:
        return str(value)

    digits_est = math.floor(math.log10(value)) + 1
    if digits_est <= 120:
        return str(value)

    tail = f"{value % (10**30):030d}"
    text = str(value)
    return f"{text[:30]}...{tail} (цифр: {len(text)})"


