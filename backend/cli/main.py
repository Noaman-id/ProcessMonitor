from backend.logger import Logger
import typer
from backend.cli.daemon_client import (
    ensure_daemon_running, stop_daemon, read_daemon_info, check_health, DaemonInfo, DAEMON_JSON,
)

app_logger = Logger()
app = typer.Typer()

@app.command()
def daemon(action: str) -> None:
    if action == "start":
        ensure_daemon_running(app_logger)
        return

    if action not in ("stop", "info"):
        raise typer.BadParameter("wrong argument, try start, stop or info")

    info_daemon: DaemonInfo | None = read_daemon_info(app_logger)
    if not info_daemon:
        app_logger.log("ERROR", f"no daemon found to {action}")
        return

    if action == "stop":
        stop_daemon(info_daemon, app_logger)
    elif action == "info":
        if check_health(info_daemon, app_logger):
            print("the daemon is UP.")
            print("details:")
            with open(DAEMON_JSON, "r") as file:
                print(file.read())
        else:
            print("the daemon is DOWN.")

if __name__ == "__main__":
    app()
