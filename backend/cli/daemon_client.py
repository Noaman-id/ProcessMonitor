import subprocess
import sys
from pathlib import Path
from dataclasses import dataclass, asdict
import httpx
import json
import os
import signal
from backend.logger import Logger
import psutil
import fcntl
from datetime import datetime
import time

STATE_DIR = Path.home() / ".processmonitor"
DAEMON_JSON = STATE_DIR / "daemon.json"
DAEMON_LOCK = STATE_DIR / "daemon.lock"
DAEMON_LOG = STATE_DIR / "daemon.log"
DEFAULT_PORT = 8756
DEATH_TIMEOUT = 1
HEALTH_TIMEOUT = 0.3
STARTUP_TIMEOUT = 5.0

@dataclass
class DaemonInfo():
    pid : int
    host : str
    port : int
    started_at : str
    create_time : float


def read_daemon_info(logger : Logger)-> DaemonInfo | None:
    if DAEMON_JSON.is_file():
        logger.log("DEBUG", "daemon.json found.")
        with open(DAEMON_JSON, "r") as file :
            try: 
                content = json.load(file)
                daemon_info = DaemonInfo(content['pid'],content['host'],content['port'],content['started_at'],content['create_time'],)
                return daemon_info
            except:
                logger.log("ERROR", "json file malformed")
    else:
        logger.log("ERROR","daemon.json is not found!")
    return None

def check_health(info : DaemonInfo, logger : Logger)-> bool:
    try:
        response = httpx.get(f"http://{info.host}:{info.port}/health", timeout=HEALTH_TIMEOUT)
        if response.status_code == 200:
            logger.log("DEBUG", "daemon's health is up")
            return True
    except:
        logger.log("ERROR", "daemon's health is down!")
    return False
    
def is_stable(info : DaemonInfo, logger : Logger)-> bool:
    try:
        os.kill(info.pid, 0)
        if psutil.Process(info.pid).create_time() == info.create_time:
            logger.log("DEBUG", "daemon is stable")
            return True
    except:
        logger.log("ERROR", "daemon not stable or dead")
    return False

def spawn_daemon(logger : Logger)-> DaemonInfo:

    STATE_DIR.mkdir(parents=True, exist_ok=True)
    log_file = open(DAEMON_LOG, "a")
    process = subprocess.Popen(
        [sys.executable, "-m", "backend.main"],
        stdout=log_file, stderr=log_file, stdin=subprocess.DEVNULL,
        start_new_session=True,
    )
    logger.log("INFO", f"spawned daemon pid={process.pid}")

    info= DaemonInfo(
        pid=process.pid,
        host="127.0.0.1",
        port=DEFAULT_PORT,
        started_at=datetime.now().isoformat(),
        create_time=psutil.Process(process.pid).create_time()
    )

    deadline = time.monotonic() + STARTUP_TIMEOUT
    while time.monotonic() < deadline:
        if process.poll() is not None:
            logger.log("ERROR", f"daemon exited immediatly (code {process.returncode}), see {DAEMON_LOG}")
            raise RuntimeError("daemon failed to start")
        if check_health(info,logger):
            _write_daemon_info(info)
            return info
        time.sleep(0.1)

    logger.log("ERROR", f"daemon did not become healthy within {STARTUP_TIMEOUT}s, see {DAEMON_LOG}")
    raise RuntimeError("daemon failed to start in time")

def _write_daemon_info(info : DaemonInfo)->None:
    tmp = DAEMON_JSON.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(asdict(info)))
    tmp.rename(DAEMON_JSON)


def ensure_daemon_running(logger : Logger)-> DaemonInfo:
    info : DaemonInfo | None= read_daemon_info(logger)
    if info and check_health(info, logger):
        return info
    
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    lock_file = os.open(DAEMON_LOCK, os.O_CREAT | os.O_RDWR)

    try:
        fcntl.flock(lock_file, fcntl.LOCK_EX)

        info = read_daemon_info(logger)
        if info and check_health(info, logger):
            return info

        if info and not is_stable(info, logger):
            DAEMON_JSON.unlink(missing_ok=True)
            logger.log("INFO", "stale daemon.json found, removed")

        return spawn_daemon(logger)
    
    finally:
        fcntl.flock(lock_file, fcntl.LOCK_UN)
        os.close(lock_file)
    


def stop_daemon(info : DaemonInfo,logger : Logger)->None:
    try:
        if psutil.Process(info.pid).create_time() == info.create_time:
            os.kill(info.pid, signal.SIGTERM)
            psutil.Process(info.pid).wait(timeout=DEATH_TIMEOUT)
            os.remove(DAEMON_JSON)
            logger.log("INFO", "daemon killed")
        else:
            logger.log("WARN", "PID belongs to another process (not killed)")
        return
    except psutil.TimeoutExpired:
        os.kill(info.pid,signal.SIGKILL)
        psutil.Process(info.pid).wait(timeout=DEATH_TIMEOUT)
        os.remove(DAEMON_JSON)
        logger.log("INFO", "daemon killed")
        return
    
    except Exception as e:
        logger.log("ERROR", f"daemon not killed : {str(e)}")
        return

if __name__ == "__main__":
    app_logger = Logger()
    info = read_daemon_info(app_logger)
    if info:
        stop_daemon(info, app_logger)