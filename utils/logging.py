import logging

class CustomLogger:
    """Custom Logger class to handle logging with default settings."""
    DEFAULT_LOG_LEVEL = logging.DEBUG

    @staticmethod
    def get_logger(name):
        """Returns a logger instance with default settings.

        Args:
            name (str): Name of the logger.

        Returns:
            logging.Logger: A configured logger instance.
        """
        logger = logging.getLogger(name)
        logger.setLevel(CustomLogger.DEFAULT_LOG_LEVEL)
        
        # Create console handler and set level to debug
        ch = logging.StreamHandler()
        ch.setLevel(CustomLogger.DEFAULT_LOG_LEVEL)
        
        # Create formatter
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        
        # Add formatter to ch
        ch.setFormatter(formatter)
        
        # Add ch to logger
        logger.addHandler(ch)
        
        return logger