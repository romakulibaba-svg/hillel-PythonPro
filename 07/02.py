import asyncio
import aiohttp
 

async def fetch_content(session: aiohttp.ClientSession, url: str) -> tuple[str, str]:
    try:
        async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as resp:
            await resp.read()
            return url, str(resp.status)
    except (aiohttp.ClientError, asyncio.TimeoutError) as exc:
        return url, f"Error: {type(exc).__name__}: {exc}"


async def fetch_all(urls: list[str]) -> None:
    headers = {"User-Agent": "Mozilla/5.0"}

    async with aiohttp.ClientSession(headers=headers) as session:
        tasks = [fetch_content(session, url) for url in urls]
        results = await asyncio.gather(*tasks)

    for url, status in results:
        print(f"URL: {url}, Status: {status}")


if __name__ == "__main__":
    asyncio.run(fetch_all([
        "https://httpbin.org/delay/3",
        "https://httpbin.org/delay/2",
        "https://httpbin.org/delay/4",
        "https://httpbin.org/wrong/",
        "https://httpbin.org/delay/1",
        "https://hard.rozetka.com.ua/ua/videocards/c80087/",
    ]))
