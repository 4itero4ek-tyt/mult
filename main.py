from multiprocessing import Process, Queue


def worker(part: list[int], index: int, q: Queue) -> None:
    q.put((index, [x * x for x in part]))


def parallel_squares(numbers: list[int], workers: int = 3) -> list[int]:
    """Считает квадраты чисел параллельно и возвращает в исходном порядке."""
    if not numbers:
        return []

    workers = max(1, min(workers, len(numbers)))
    parts = []
    chunk_size = (len(numbers) + workers - 1) // workers
    for i in range(0, len(numbers), chunk_size):
        parts.append(numbers[i:i + chunk_size])

    q: Queue = Queue()
    processes: list[Process] = []

    for i, part in enumerate(parts):
        p = Process(target=worker, args=(part, i, q))
        p.start()
        processes.append(p)

    result_parts = [None] * len(parts)
    for _ in parts:
        i, squared = q.get()
        result_parts[i] = squared

    for p in processes:
        p.join()

    result: list[int] = []
    for part in result_parts:
        result.extend(part)
    return result


if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print("Исходный список:", numbers)
    print("Квадраты:", parallel_squares(numbers))
