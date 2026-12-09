import ssl
import threading
import time
import urllib.request
import certifi

context = ssl.create_default_context(cafile=certifi.where())
headers = {"User-Agent": "Mozilla/5.0"}
urls = [
    "https://example.com",
    "https://www.python.org",
    "https://www.wikipedia.org",
]


def fetch_url(url):
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, context=context) as response:
        data = response.read()
        print(f"URL: {url}, Статус: {response.status}, Розмір відповіді (байт): {len(data)}")


def run_sequential(url_list):
    print("--- Послідовне виконання ---")
    start = time.perf_counter()

    for url in url_list:
        fetch_url(url)

    end = time.perf_counter()
    elapsed = end - start
    print(f"Час виконання (послідовно): {elapsed:.4f} секунд\n")
    return elapsed


def run_threaded(url_list):
    print("--- Багатопоточне виконання (threading) ---")
    start = time.perf_counter()

    threads = []
    for url in url_list:
        t = threading.Thread(target=fetch_url, args=(url,))
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    end = time.perf_counter()
    elapsed = end - start
    print(f"Час виконання (потоки): {elapsed:.4f} секунд\n")
    return elapsed


if __name__ == "__main__":
    seq_time = run_sequential(urls)
    thr_time = run_threaded(urls)

    print("--- Підсумок ---")
    print(f"Послідовно: {seq_time:.4f} с | Потоки: {thr_time:.4f} с")