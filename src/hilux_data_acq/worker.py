import click

from .services.worker.launcher import launch_service

@click.command()
@click.option("--socket-path")
@click.option("--nrstats", default=128)
@click.option("--worker-name")
def cli(socket_path, nrstats, worker_name):
    launch_service(socket_path, nrstats, worker_name)
