# app/rate_limiter.py

import time
from collections import defaultdict

# config (easy to explain + change)
REQUEST_LIMIT = 10          # requests
WINDOW_SECONDS = 60         # per minute

# in-memory store
client_requests = defaultdict(list)

def is_rate_limited(client_id: str) -> bool:
    now = time.time()

    # keep only requests within the time window
    requests = [
        t for t in client_requests[client_id]
        if now - t < WINDOW_SECONDS
    ]

    client_requests[client_id] = requests

    if len(requests) >= REQUEST_LIMIT:
        return True

    # record this request
    client_requests[client_id].append(now)
    return False