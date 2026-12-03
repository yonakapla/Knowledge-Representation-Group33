import csv
import time

RUNS = 15


def timed(call):
    started = time.perf_counter()
    result = call()
    return result, time.perf_counter() - started


def write_times(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["bar", "run", "seconds"])
        writer.writerows(rows)
