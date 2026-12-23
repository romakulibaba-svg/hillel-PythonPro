import asyncio
import random


async def producer(queue: asyncio.Queue, total_tasks: int, num_consumers: int) -> None:
    for task_id in range(1, total_tasks + 1):
        await asyncio.sleep(1)
        task = f"task-{task_id}"
        await queue.put(task)
        print(f"[Producer] Додав {task} (у черзі: {queue.qsize()})")

    for _ in range(num_consumers):
        await queue.put(None)


async def consumer(name: str, queue: asyncio.Queue) -> None:
    while True:
        task = await queue.get()
        try:
            if task is None:
                return

            work_time = random.uniform(2, 3)
            print(f"[{name}] Почав {task} (робота ~{work_time:.2f} с)")
            await asyncio.sleep(work_time)
            print(f"[{name}] Завершив {task}")
        finally:
            queue.task_done()


async def main() -> None:
    queue: asyncio.Queue = asyncio.Queue(maxsize=5)
    num_consumers = 3
    total_tasks = 10

    await asyncio.gather(
        producer(queue, total_tasks=total_tasks, num_consumers=num_consumers),
        *(consumer(f"Consumer-{i}", queue) for i in range(1, num_consumers + 1)),
    )
    await queue.join()
    print("Усі завдання виконано.")


if __name__ == "__main__":
    asyncio.run(main())
