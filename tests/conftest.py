import pytest
import tempfile
import os

@pytest.fixture
def temp_db():
    fd, path = tempfile.mkstemp()
    yield path
    os.close(fd)
    os.remove(path)
