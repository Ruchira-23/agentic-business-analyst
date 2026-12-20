from contextvars import ContextVar
from contextlib import contextmanager

activity_log = ContextVar("activity_log", default=None)

# Enable activity tracking only for the duration of a specific
# agent request. This prevents dashboard calculations from
# appearing in the agent's execution history and helps isolate
# activity logs across concurrent requests.
#
# Restore the previous tracking context when the request ends,
# even if an exception occurs.
@contextmanager
def track_activity():
    # Create a fresh activity log for the current request.
    token = activity_log.set([])

    try:
        yield
    finally:
        # Restore the previous context, even if an error occurs.
        activity_log.reset(token)


def log_activity(tool_name: str, inputs: dict, result):
    current_log = activity_log.get()

    # Record executions only when activity tracking is active.
    if current_log is not None:
        log = {
            "tool": tool_name,
            "inputs": inputs,
            "result": result
        }

        current_log.append(log)


def get_activity():
    current_log = activity_log.get()

    # Preserve the recorded history before tracking ends.
    return current_log.copy() if current_log is not None else []


def clear_activity():
    current_log = activity_log.get()

    if current_log is not None:
        current_log.clear()