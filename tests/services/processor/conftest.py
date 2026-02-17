import os
import io
import secrets
import pytest
from unittest.mock import Mock

@pytest.fixture
def fake_socket():
    class Fake_Socket:
        def __init__(self, byte_string):
            self._stream = io.BytesIO(byte_string)

        def recv(self, n):
            return self._stream.read(n)

    def _inner(byte_string):
        return Fake_Socket(byte_string)

    return _inner

@pytest.fixture
def make_random_request():
    def _inner(method, body_length, encoding="utf-8"):
        body = secrets.token_bytes(body_length)
        header = f"{method} \r\n    Content-Length: {body_length}\r\n\r\n"
        request = header.encode("utf-8") + body

        return request

    return _inner

"""
from hilux_data_acq.services.worker import Unix_Worker_Server, Base_Worker

@pytest.fixture
def fake_worker():
    class Fake_Worker:
        pass
    
    return Fake_Worker()


@pytest.fixture
def fake_unix_worker_server(tmp_dir, fake_worker):

    def _inner(socket_name):
        socket_path = os.path.join(tmp_dir, socket_name)

        class Fake_Worker:
            pass

        worker = Fake_Worker()
        
        return Unix_Worker_Server(socket_path, worker)


    return _inner
"""                             
