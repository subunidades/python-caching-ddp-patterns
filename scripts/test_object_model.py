import pytest

from patterns.object_model import (
    AuthPlugin, CommandRouter, Counter, Database, Greeter, OrderItem,
    PluginBase, Service, greet,
)


def test_counter():
    c = Counter()
    assert c() == 1 and c(5) == 6 and c.double_step() == 8


def test_call_tracker_keeps_metadata():
    before = greet.calls
    greet("Alice"); greet("Bob")
    assert greet.calls == before + 2
    assert greet.__name__ == "greet"


def test_router():
    r = CommandRouter()
    assert r.execute("deploy", env="prod", unused=True) == "Deploying to prod (force=False)"
    assert r.api_users(42) == "Dynamic route: users with (42,)"
    assert r.run_all() == ["Done 1", "Done 2"]
    with pytest.raises(AttributeError):
        r.misspelled


def test_registry_and_singleton():
    assert PluginBase.registry["auth"] is AuthPlugin
    assert Database() is Database()


def test_descriptors():
    item = OrderItem(10, 3)
    assert item.total == 30
    item.price = 20
    assert item.total == 30  # cached, not recomputed
    with pytest.raises(ValueError):
        item.quantity = -1
    assert "total" in item.__dict__


def test_method_binding():
    g = Greeter()
    assert g.hello() == Greeter.hello(g)
    assert g.hello.__self__ is g
    g.hello = lambda: "override"
    assert g.hello() == "override" and Greeter().hello() == "hi"


def test_cooperative_inheritance():
    assert Service().execute() == "[LOG] [AUTH] Base"
    names = [c.__name__ for c in Service.__mro__]
    assert names == ["Service", "LoggingMixin", "AuthMixin", "Base", "object"]
