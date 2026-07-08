from logger import Logger
import sys
import typer

commands : list[str] = sys.argv
app_logger = Logger("DEBUG")

app = typer.Typer()

@app.command()
def monpro():
    run_command :str = "run -- "
    for command in commands:
        run_command += command
