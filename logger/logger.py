import logging
from pathlib import Path

DEBUG = False  # Set to True when debugging

logger = logging.getLogger(__name__)

if DEBUG:
    logging.basicConfig(
        level=logging.DEBUG,
        format="[%(pathname)s] %(levelname)s | %(asctime)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(Path(__file__).resolve().parent / "log.txt"),
        ],
    )

# Usage
logger.info("Something happened")
logger.warning("Careful")
logger.error("Broke")
