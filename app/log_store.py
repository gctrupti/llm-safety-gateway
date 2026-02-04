from typing import List
from app.models import RequestLog

REQUEST_LOGS: List[RequestLog] = []

MAX_LOGS = 1000  # prevent memory explosion

def add_log(log: RequestLog):
    REQUEST_LOGS.append(log)
    if len(REQUEST_LOGS) > MAX_LOGS:
        REQUEST_LOGS.pop(0)

def get_logs(limit: int = 50):
    """
    Returns latest logs (newest first)
    """
    return REQUEST_LOGS[::-1][:limit]