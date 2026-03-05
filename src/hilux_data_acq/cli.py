import click
from .services.processor.launcher import launch_service

@click.command()
@click.option("--path")
@click.option("--nrstats")
def cli(path, nrstats):
    launch_service(path, nrstats)

