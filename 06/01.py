import multiprocessing as mp
import time
import random


def sum_even_positive(chunk):
    total_sum = 0
    for n in chunk:
        if n > 0 and n % 2 == 0:
            total_sum += n
    return total_sum
    
    
def separation_of_work(data, parts):
    chunk_size = len(data) // parts
    chunks = []
    for p in range(parts):
        start = p * chunk_size
        end = len(data) if p == parts - 1 else start + chunk_size
        chunks.append(data[start:end])
    return chunks

def run_sequential(chunks):
    start = time.perf_counter()
    total = 0
    for chunk in chunks:
        total += sum_even_positive(chunk)
    end = time.perf_counter()
    print(f"Сума парних додатних чисел (послідовно): {total}")
    print(f"Час виконання (послідовно): {end - start:.4f} секунд")
    return total


def run_multiprocessing(chunks, parts):
    start = time.perf_counter()
    with mp.Pool(processes=parts) as pool:
        results = pool.map(sum_even_positive, chunks)
    total = sum(results)
    end = time.perf_counter()
    print(f"Сума парних додатних чисел (мультипроцесинг): {total}")
    print(f"Час виконання (мультипроцесинг): {end - start:.4f} секунд")
    return total

if __name__ == "__main__":
    count = 50_000_000
    parts = mp.cpu_count()
    numbers = [random.randint(-100, 1000) for _ in range(count)]
    chunks = separation_of_work(numbers, parts)

    run_sequential(chunks)
    run_multiprocessing(chunks, parts)