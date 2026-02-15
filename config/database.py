import os

class DatabaseConfig:
    """Class to handle database configuration."""

    def __init__(self):
        self._config = {
            'database_url': os.getenv('DATABASE_URL', 'sqlite:///default.db'),
            'echo': bool(os.getenv('SQLALCHEMY_ECHO', False)),
            'pool_size': int(os.getenv('SQLALCHEMY_POOL_SIZE', 10)),
            'max_overflow': int(os.getenv('SQLALCHEMY_MAX_OVERFLOW', -1)),
        }

    @property
    def config(self):
        """Return the database configuration dictionary."""
        return self._config

# Usage example:
# db_config = DatabaseConfig()
# print(db_config.config)