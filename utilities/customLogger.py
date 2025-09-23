import logging
import os

class LogGen:
    @staticmethod
    def loggen():
        # Ensure logs folder exists
        log_dir = os.path.join(os.path.abspath(os.curdir), "logs")
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)

        log_file = os.path.join(log_dir, "automation.log")

        # Avoid duplicate handlers (important in pytest)
        logger = logging.getLogger("automation")
        if not logger.handlers:
            file_handler = logging.FileHandler(log_file, mode="a")
            formatter = logging.Formatter("%(asctime)s: %(levelname)s: %(message)s",
                                          datefmt="%m/%d/%Y %I:%M:%S %p")
            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)
            logger.setLevel(logging.DEBUG)

        return logger
