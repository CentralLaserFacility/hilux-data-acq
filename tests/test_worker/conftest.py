import subprocess
import os
import pytest

@pytest.fixture
def worker(scope="module"):
    def __inner(socket_path, worker_name, nrstats):
        p = subprocess.Popen(["launch-worker",
                              "--socket-path", socket_path,
                              "--worker-name", worker_name,
                              "--nrstats", nrstats
                              ])

        yield p

        p.kill()
        os.remove(socket_path)

    return __inner
