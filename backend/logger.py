from enum import Enum
from datetime import datetime

RED = '\033[31m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
RESET = '\033[0m' 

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
            level = LoggerLevel[level.upper()]
        if level.value >= self._loglevel.value:
            if level.value < LoggerLevel.WARN.value:
                print(f"{GREEN}[{level.name}]{RESET} {datetime.now()}: {message}")
            elif level.value == LoggerLevel.WARN.value:
                print(f"{YELLOW}[{level.name}]{RESET} {datetime.now()}: {message}")
            elif level.value > LoggerLevel.WARN.value:
                print(f"{RED}[{level.name}]{RESET} {datetime.now()}: {message}")