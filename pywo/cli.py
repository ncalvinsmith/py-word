from .pywo import pywordle
import typer

app = typer.Typer()
app.command()(pywordle)

def main():
    return app()
