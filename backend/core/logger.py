import time
import logging
from functools import wraps

logger = logging.getLogger("mycollege")

def timed(func):
    @wraps(func)  # <-- this line fixes Swagger docs showing 'wrapper'
    def wrapper(*args, **kwargs):
        start = time.time()
        try:
            return func(*args, **kwargs)
        finally:
            duration = (time.time() - start) * 1000
            logger.info(f"{func.__name__} took {duration:.2f} ms")
    return wrapper
