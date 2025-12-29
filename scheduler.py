from tasks import process_data
from datetime import datetime
import logging

# ---------------- Logging Setup ----------------
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)
logger = logging.getLogger(__name__)

# ---------------- Schedule Tasks ----------------
def schedule_tasks():
    for i in range(5):
        process_data.delay(f"Task-{i}")
    logger.info(f"Scheduled 5 tasks at {datetime.now()}")

if __name__ == "__main__":
    schedule_tasks()
