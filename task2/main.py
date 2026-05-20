import random
import time

from sliding_window_rate_limiter import SlidingWindowRateLimiter


def print_message_status(
    message_id: int,
    user_id: int,
    is_allowed: bool,
    wait_time: float,
) -> None:
    if is_allowed:
        status = "✓"
    else:
        status = f"× (очікування {wait_time:.1f}с)"

    print(f"Повідомлення {message_id:2d} | Користувач {user_id} | {status}")


def simulate_messages(
    limiter: SlidingWindowRateLimiter,
    start_message_id: int,
    end_message_id: int,
    should_sleep: bool = True,
) -> None:
    for message_id in range(start_message_id, end_message_id + 1):
        user_id = message_id % 5 + 1
        allowed = limiter.record_message(str(user_id))
        wait_time = limiter.time_until_next_allowed(str(user_id))

        print_message_status(message_id, user_id, allowed, wait_time)

        if should_sleep:
            time.sleep(random.uniform(0.1, 1.0))


def test_rate_limiter() -> None:
    limiter = SlidingWindowRateLimiter(window_size=10, max_requests=1)

    print("=== Симуляція потоку повідомлень ===")
    simulate_messages(limiter, 1, 10)

    print("Очікуємо 4 секунди...")
    time.sleep(4)

    print("=== Нова серія повідомлень після очікування ===")
    simulate_messages(limiter, 11, 20)


if __name__ == "__main__":
    test_rate_limiter()
