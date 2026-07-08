from enum import Enum

class LoggerLevel(Enum):
    DEBUG = 10
    INFO = 20
    WARN = 30
    ERROR = 40
    FATAL = 50

class Logger():
    def __init__(self, loglevel : str | int = "DEBUG") -> None:
        self._loglevel : LoggerLevel = LoggerLevel[loglevel] if isinstance(loglevel, str ) else  LoggerLevel(loglevel)

    def set_LogLevel(self, level : str | LoggerLevel) -> None:
        if isinstance(level, str):
            level = LoggerLevel[level.upper()]
        self._loglevel = level

    def log(self, level : str | LoggerLevel, message : str):
        if isinstance(level, str):
            loglevel = LoggerLevel(level)
        if loglevel.value >= self._loglevel.value:
            print(f"[{loglevel.name}]: {message}")
