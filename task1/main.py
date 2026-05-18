import random
import time

from lru_cache import LRUCache


N = 100_000
Q = 50_000
CACHE_CAPACITY = 1_000


def make_queries(n, q, hot_pool=30, p_hot=0.95, p_update=0.03):
    hot = [
        (random.randint(0, n // 2), random.randint(n // 2, n - 1))
        for _ in range(hot_pool)
    ]
    queries = []

    for _ in range(q):
        if random.random() < p_update:
            idx = random.randint(0, n - 1)
            val = random.randint(1, 100)
            queries.append(("Update", idx, val))
        else:
            if random.random() < p_hot:
                left, right = random.choice(hot)
            else:
                left = random.randint(0, n - 1)
                right = random.randint(left, n - 1)
            queries.append(("Range", left, right))

    return queries


def range_sum_no_cache(array: list[int], left: int, right: int) -> int:
    return sum(array[left:right + 1])


def update_no_cache(array: list[int], index: int, value: int) -> None:
    array[index] = value


def range_sum_with_cache(
    array: list[int],
    left: int,
    right: int,
    cache: LRUCache,
) -> int:
    key = (left, right)
    cached_value = cache.get(key)

    if cached_value != -1:
        return cached_value

    result = sum(array[left:right + 1])
    cache.put(key, result)
    return result


def update_with_cache(
    array: list[int],
    index: int,
    value: int,
    cache: LRUCache,
) -> None:
    array[index] = value

    keys_to_delete = [
        key for key in cache.cache.keys()
        if key[0] <= index <= key[1]
    ]

    for key in keys_to_delete:
        cache.delete(key)


def process_queries_no_cache(array: list[int], queries: list[tuple]) -> None:
    for query in queries:
        if query[0] == "Range":
            _, left, right = query
            range_sum_no_cache(array, left, right)
        elif query[0] == "Update":
            _, index, value = query
            update_no_cache(array, index, value)


def process_queries_with_cache(
    array: list[int],
    queries: list[tuple],
    cache: LRUCache,
) -> None:
    for query in queries:
        if query[0] == "Range":
            _, left, right = query
            range_sum_with_cache(array, left, right, cache)
        elif query[0] == "Update":
            _, index, value = query
            update_with_cache(array, index, value, cache)


def measure_time(func, *args) -> float:
    start = time.perf_counter()
    func(*args)
    return time.perf_counter() - start


def main() -> None:
    original_array = [random.randint(1, 100_000) for _ in range(N)]
    queries = make_queries(N, Q)

    array_no_cache = original_array.copy()
    array_with_cache = original_array.copy()
    cache = LRUCache(CACHE_CAPACITY)

    no_cache_time = measure_time(process_queries_no_cache, array_no_cache, queries)
    with_cache_time = measure_time(
        process_queries_with_cache,
        array_with_cache,
        queries,
        cache,
    )

    speedup = no_cache_time / with_cache_time if with_cache_time else float("inf")

    print("Результати виконання:")
    print(f"Без кешу : {no_cache_time:.2f} c")
    print(f"LRU-кеш  : {with_cache_time:.2f} c  (прискорення x{speedup:.2f})")


if __name__ == "__main__":
    main()
