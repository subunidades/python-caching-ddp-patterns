"""Section 2.3. Copy into settings.py. Not importable on its own.

Put JsonSerde and ProductCache (patterns/slots_cache.py) in
myproject/cache_serializers.py.
"""
from myproject.cache_serializers import JsonSerde  # noqa: F401

CACHES = {"default": {
    "BACKEND": "django.core.cache.backends.memcached.PyMemcacheCache",
    "LOCATION": "127.0.0.1:11211",
    "OPTIONS": {"no_delay": True, "ignore_exc": True,
                "max_pool_size": 16, "serde": JsonSerde()},
}}
