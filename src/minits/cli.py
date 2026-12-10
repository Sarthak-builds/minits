import typer

from minits import __version__

app = typer.Typer(help="Minits: private, local-first meeting memory.", no_args_is_help=True)


@app.callback()
def main() -> None:
    """Minits CLI."""


@app.command()
def version() -> None:
    """Print the version."""
    typer.echo(__version__)
