from pywordle.py_wordle import pywordle_play
import typer

app = typer.Typer()
app.command()(pywordle_play)

def main():
    return app()
