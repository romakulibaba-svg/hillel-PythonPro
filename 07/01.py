import asyncio
import random
import time


async def download_page(url: str) -> str:
    delay = random.uniform(1, 5)
    await asyncio.sleep(delay)
    print(f"Завантажено {url} за {delay:.2f} с")
    return url


async def main(urls: list[str]) -> list[str]:
    tasks = [download_page(url) for url in urls]
    results = await asyncio.gather(*tasks)
    return results


if __name__ == "__main__":
    urls = [
        "https://example.com/1",
        "https://example.com/2",
        "https://example.com/3",
        "https://example.com/4",
        "https://example.com/5",
        "https://example.com/6",
        "https://example.com/7",
    ]

    start = time.perf_counter()
    downloaded = asyncio.run(main(urls))
    elapsed = time.perf_counter() - start
    print(f"Готово ({len(downloaded)} стор.) за {elapsed:.2f} с")
