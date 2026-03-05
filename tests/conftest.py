import asyncio
import time
import shutil, tempfile

import pytest
import numpy as np

@pytest.fixture
def tmp_dir(scope="session"):
    d = tempfile.mkdtemp(suffix="-hilux-test", dir=tempfile.gettempdir())
    yield d
    
    shutil.rmtree(d)

@pytest.fixture
def random_array():
    class __random_array:
        def __init__(self, seed=None):
            seed = seed or int(time.time())
            self.rng = np.random.default_rng(seed)

        def __call__(self, *shape):
            return self.rng.standard_normal(shape)

    return __random_array
