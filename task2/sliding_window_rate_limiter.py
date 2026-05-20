import time
from collections import deque
from typing import Deque, Dict


class SlidingWindowRateLimiter:
    def __init__(self, window_size: int = 10, max_requests: int = 1):
        self.window_size = window_size
        self.max_requests = max_requests
        self.user_requests: Dict[str, Deque[float]] = {}

    def _cleanup_window(self, user_id: str, current_time: float) -> None:
        if user_id not in self.user_requests:
            self.user_requests[user_id] = deque()

        window_start = current_time - self.window_size
        requests = self.user_requests[user_id]

        while requests and requests[0] <= window_start:
            requests.popleft()

    def can_send_message(self, user_id: str) -> bool:
        current_time = time.time()
        self._cleanup_window(user_id, current_time)
        return len(self.user_requests[user_id]) < self.max_requests

    def record_message(self, user_id: str) -> bool:
        current_time = time.time()
        self._cleanup_window(user_id, current_time)

        if len(self.user_requests[user_id]) < self.max_requests:
            self.user_requests[user_id].append(current_time)
            return True

        return False

    def time_until_next_allowed(self, user_id: str) -> float:
        current_time = time.time()
        self._cleanup_window(user_id, current_time)

        requests = self.user_requests[user_id]

        if len(requests) < self.max_requests:
            return 0.0

        oldest_request_time = requests[0]
        wait_time = self.window_size - (current_time - oldest_request_time)

        return max(0.0, wait_time)
