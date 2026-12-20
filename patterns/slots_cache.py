"""Part 2. __slots__ and Memcached (sections 2.1 to 2.3)."""
import json
from dataclasses import asdict, dataclass


@dataclass(slots=True)
class Point:
    x: int
    y: int


@dataclass(slots=True)
class ProductCache:
    sku: str
    price_cents: int
    in_stock: bool


class JsonSerde:
    """pymemcache serde. Flag 2 marks a ProductCache, flag 1 plain JSON."""

    def serialize(self, key, value):
        if isinstance(value, ProductCache):
            return json.dumps(asdict(value)).encode(), 2
        return json.dumps(value).encode(), 1

    def deserialize(self, key, value, flags):
        data = json.loads(value)
        return ProductCache(**data) if flags == 2 else data


def pickle_client(host="127.0.0.1", port=11211):
    from pymemcache.client.base import Client
    from pymemcache.serde import pickle_serde
    return Client((host, port), serde=pickle_serde)


def json_client(host="127.0.0.1", port=11211):
    from pymemcache.client.base import Client
    return Client((host, port), serde=JsonSerde())
