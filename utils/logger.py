import logging
from pathlib import Path
ROOT_DIR = Path(__file__).resolve().parent.parent

LOG_DIR = ROOT_DIR/"reports"
LOG_DIR.mkdir(exist_ok=True)

def get_logger(name):
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        formatter = logging.Formatter("%(asctime)s|%(levelname)s|%(name)s|%(message)s")
        handler = logging.FileHandler(LOG_DIR/"automation.log",encoding="utf-8")
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger    