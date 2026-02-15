from typing import Optional

class CustomLogger:
    DEFAULT_LOG_LEVEL = 20  # Using an integer for log level instead of string to avoid name conflicts with stdlib module

    @staticmethod
    def get_logger(name: str) -> 'CustomLogger':
        logger = logging.getLogger(name)
        logger.setLevel(CustomLogger.DEFAULT_LOG_LEVEL)
        
        ConsoleHandler = logging.StreamHandler()
        ConsoleHandler.setLevel(CustomLogger.DEFAULT_LOG_LEVEL)

        Formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        ConsoleHandler.setFormatter(Formatter)

        logger.addHandler(ConsoleHandler)
        return CustomLogger()

    def __init__(self):
        self.logger = CustomLogger.get_logger(__class__.__name__)

    def debug(self, msg: str) -> None:
        self.logger.debug(msg)

    def info(self, msg: str) -> None:
        self.logger.info(msg)

    def warning(self, msg: str) -> None:
        self.logger.warning(msg)

    def error(self, msg: str) -> None:
        self.logger.error(msg)

    def critical(self, msg: str) -> None:
        self.logger.critical(msg)