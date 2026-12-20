import pickle

import pytest

from patterns.slots_cache import JsonSerde, Point, ProductCache


def test_slots_block_new_attributes():
    p = Point(1, 2)
    assert not hasattr(p, "__dict__")
    with pytest.raises(AttributeError):
        p.z = 3


def test_slotted_pickle_roundtrip():
    p = ProductCache("SKU-991", 2499, True)
    assert pickle.loads(pickle.dumps(p, protocol=pickle.HIGHEST_PROTOCOL)) == p


def test_json_serde_roundtrip():
    s = JsonSerde()
    p = ProductCache("SKU-991", 2499, True)
    data, flag = s.serialize("k", p)
    assert flag == 2 and s.deserialize("k", data, flag) == p
    data, flag = s.serialize("k", {"a": 1})
    assert flag == 1 and s.deserialize("k", data, flag) == {"a": 1}


def test_memcached_roundtrip(need_memcached):
    pytest.importorskip("pymemcache")
    from patterns.slots_cache import json_client, pickle_client
    p = ProductCache("SKU-991", 2499, True)
    for client in (pickle_client(), json_client()):
        client.set("sku:v1:test", p, expire=30)
        assert client.get("sku:v1:test") == p
