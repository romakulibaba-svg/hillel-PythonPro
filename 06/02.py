import time
import random
import threading

def create_test_files(file_count, lines_per_file, target_text):
    file_names = []
    for i in range(1, file_count + 1):
        file_name = f"test_file_{i}.txt"
        with open(file_name, "w", encoding="utf-8") as f:
            for _ in range(lines_per_file):
                if random.random() < 0.05: 
                    f.write(target_text + "\n")
                else:
                    f.write("This is a test line.\n")
        file_names.append(file_name)
    return file_names


def search_in_file(file_name, target_text):
    count = 0
    with open(file_name, "r", encoding="utf-8") as f:
        for line in f:
            if target_text in line:
                count += 1
    return count


def run_sequential(file_names, target_text):
    start = time.perf_counter()
    total_count = 0
    for file_name in file_names:
        total_count += search_in_file(file_name, target_text)
    end = time.perf_counter()
    print(f"Знайдено '{target_text}' у {total_count} рядках (послідовно)")
    print(f"Час виконання (послідовно): {end - start:.4f} секунд")
    return total_count


def run_threads(file_names, target_text):
    start = time.perf_counter()
    total_count = 0
    threads = []
    results = [0] * len(file_names)

    def thread_function(index, file_name):
        results[index] = search_in_file(file_name, target_text)

    for i, file_name in enumerate(file_names):
        t = threading.Thread(target=thread_function, args=(i, file_name))
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    total_count = sum(results)
    end = time.perf_counter()
    print(f"Знайдено '{target_text}' у {total_count} рядках (потоки)")
    print(f"Час виконання (потоки): {end - start:.4f} секунд")
    return total_count

if __name__ == "__main__":
    file_count = 5
    lines_per_file = 300_000
    target_text = "TARGET_PATTERN"
    file_names = create_test_files(file_count, lines_per_file, target_text)
    seq_total = run_sequential(file_names, target_text)
    thr_total = run_threads(file_names, target_text)
    assert seq_total == thr_total, "Кількість збігів не співпала!"