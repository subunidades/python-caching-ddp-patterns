import socket

import pytest


def memcached_up(host="127.0.0.1", port=11211):
    try:
        with socket.create_connection((host, port), timeout=0.5):
            return True
    except OSError:
        return False


@pytest.fixture
def need_memcached():
    if not memcached_up():
        pytest.skip("Memcached not running on 127.0.0.1:11211 (docker compose up -d)")
