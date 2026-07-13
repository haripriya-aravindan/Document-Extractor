import logging
import os
import sys
import config


def setup_logging():
    level_name = getattr(config, "LOG_LEVEL", "INFO")
    level = getattr(logging, level_name.upper(), logging.INFO)

    handlers = [logging.StreamHandler(sys.stdout)]
    if getattr(config, "LOG_FILE", None):
        handlers.append(logging.FileHandler(config.LOG_FILE))

    logging.basicConfig(
        level=level,
        handlers=handlers,
        format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    logging.captureWarnings(True)


def get_logger(name=None):
    return logging.getLogger(name if name else __name__)
