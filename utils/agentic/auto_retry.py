import time
from functools import wraps

# Retries a flaky action before allowing it to fail finally.

def auto_retry(max_attempts=2, delay=1):
    """
    Retries a flaky action before marking it as failed.
    Useful for temporary UI delays or click failures.
    """

    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            last_exception = None

            for attempt in range(1, max_attempts + 1):
                try:
                    return function(*args, **kwargs)
                except Exception as exception:
                    last_exception = exception
                    if attempt < max_attempts:
                        time.sleep(delay)

            raise last_exception

        return wrapper

    return decorator