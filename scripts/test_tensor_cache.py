import pytest

torch = pytest.importorskip("torch")
pytest.importorskip("lz4")
pytest.importorskip("pymemcache")

from patterns.tensor_cache import CachedDataset, pack, unpack  # noqa: E402


class FakeClient:
    def __init__(self):
        self.store = {}

    def get(self, key):
        return self.store.get(key)

    def set(self, key, value, noreply=False):
        self.store[key] = value


class DeadClient:
    def get(self, key):
        raise OSError("down")

    def set(self, key, value, noreply=False):
        raise OSError("down")


def test_pack_roundtrip():
    t = torch.randn(3, 8, 8)
    assert torch.equal(unpack(pack(t)), t)


def test_hit_returns_identical_random_tensor():
    ds = CachedDataset([0], "t")
    ds.client = FakeClient()
    first, second = ds[0], ds[0]
    assert torch.equal(first, second)


def test_falls_back_when_cache_down():
    ds = CachedDataset([0], "t")
    ds.client = DeadClient()
    assert ds[0].shape == (3, 224, 224)


def test_namespaces_do_not_collide():
    client = FakeClient()
    a, b = CachedDataset([0], "a"), CachedDataset([0], "b")
    a.client = b.client = client
    a[0]; b[0]
    assert set(client.store) == {"a:0", "b:0"}


def test_live_memcached(need_memcached):
    ds = CachedDataset([0], "pytest-live")
    assert torch.equal(ds[0], ds[0])
