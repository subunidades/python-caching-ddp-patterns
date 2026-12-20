"""Tests that pin specific claims made in the guide, so a version change that breaks one fails CI."""
import pickle

import pytest

from patterns.slots_cache import JsonSerde, ProductCache


def test_protocol0_fails_on_bare_slots():
    class Bare:
        __slots__ = ("x",)

        def __init__(self):
            self.x = 1

    with pytest.raises(TypeError, match="__getstate__"):
        pickle.dumps(Bare(), protocol=0)


def test_oversize_item_raises_only_with_noreply_false(need_memcached):
    pytest.importorskip("pymemcache")
    from pymemcache.client.base import Client
    from pymemcache.exceptions import MemcacheError

    c = Client(("127.0.0.1", 11211), connect_timeout=1, timeout=1)
    big = b"x" * (9 * 1024 * 1024)  # above both the 1 MB default and the 8 MB compose limit
    with pytest.raises(MemcacheError):
        c.set("big-a", big, noreply=False)
    assert c.set("big-b", big, noreply=True) is True  # silently dropped
    assert c.get("big-b") is None


def _django_cache(serde, ignore_exc):
    pytest.importorskip("django")
    from django.conf import settings
    if not settings.configured:
        settings.configure()
    from django.core.cache.backends.memcached import PyMemcacheCache
    return PyMemcacheCache("127.0.0.1:11211", {
        "OPTIONS": {"no_delay": True, "ignore_exc": ignore_exc,
                    "max_pool_size": 16, "serde": serde}})


def test_django_serde_object_roundtrips(need_memcached):
    cache = _django_cache(JsonSerde(), ignore_exc=True)
    p = ProductCache("S", 5, False)
    cache.set("dj:obj", p, 30)
    assert cache.get("dj:obj") == p


def test_django_serde_path_string_fails(need_memcached):
    p = ProductCache("S", 5, False)
    swallowed = _django_cache("patterns.slots_cache.JsonSerde", ignore_exc=True)
    swallowed.set("dj:path", p, 30)
    assert swallowed.get("dj:path") is None  # ignore_exc hides the failure; nothing is cached
    strict = _django_cache("patterns.slots_cache.JsonSerde", ignore_exc=False)
    with pytest.raises(AttributeError):
        strict.set("dj:path", p, 30)


def test_django_serializer_key_is_ignored(need_memcached):
    """Guide 2.3: a path under the 'serializer' key is ignored without error."""
    pytest.importorskip("django")
    from django.conf import settings
    if not settings.configured:
        settings.configure()
    from django.core.cache.backends.memcached import PyMemcacheCache
    cache = PyMemcacheCache("127.0.0.1:11211", {
        "OPTIONS": {"serializer": "myproject.cache_serializers.Missing"}})
    cache.set("dj:ser", {"a": 1}, 30)
    assert cache.get("dj:ser") == {"a": 1}
