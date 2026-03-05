import secrets
import pytest

@pytest.fixture
def random_bytes():
    def _inner(n):
        return secrets.token_bytes(n)

    return _inner

    
        
