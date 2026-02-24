import logging
import os


class Logger:

    @staticmethod
    def get_logger():

        logger = logging.getLogger("AutomationLogger")
        logger.setLevel(logging.INFO)

        if not logger.handlers:

            project_root = os.path.dirname(os.path.dirname(__file__))
            log_path = os.path.join(project_root, "automation.log")

            file_handler = logging.FileHandler(log_path)
            formatter = logging.Formatter(
                "%(asctime)s - %(levelname)s - %(message)s"
            )

            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)

        return logger