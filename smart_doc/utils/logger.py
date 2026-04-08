import logging
import os
import sys


def setup_logger(name="app_logger", log_file="logs/app.log", level=logging.DEBUG):
    os.makedirs("logs", exist_ok=True)

    logger = logging.getLogger(name)

    # 🔥 Clear old handlers (VERY IMPORTANT)
    if logger.hasHandlers():
        logger.handlers.clear()

    logger.setLevel(level)

    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    # File handler (UTF-8 FIX)
    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setLevel(level)
    file_handler.setFormatter(formatter)

    # Console handler (UTF-8 safe)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(level)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger