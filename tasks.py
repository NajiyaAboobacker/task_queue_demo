import logging
import random
import time
from celery import Celery

# ---------------- Logging Setup ----------------
logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)

# ---------------- Celery Setup ----------------
app = Celery(
    'tasks',
    broker='redis://localhost:6379/0',
    backend='redis://localhost:6379/0'
)

# ---------------- Example Task ----------------
@app.task(bind=True, max_retries=3, default_retry_delay=5)
def process_data(self, data):
    """
    Simulate processing a task with retries.
    Randomly fails to demonstrate retry logic.
    """
    try:
        logger.info(f"Processing: {data}")
        # Simulate random failure
        if random.choice([True, False]):
            raise ValueError("Random failure occurred")
        time.sleep(2)  # Simulate processing time
        logger.info(f"Processed: {data}")
        return f"Success: {data}"
    except Exception as exc:
        logger.warning(f"Error: {exc}, retrying...")
        raise self.retry(exc=exc)
