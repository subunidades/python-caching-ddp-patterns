"""Part 1. Python object model (sections 1.1 to 1.6)."""
import functools
import inspect


# 1.1 Stateful callable
class Counter:
    def __init__(self):
        self.count = 0

    def __call__(self, step=1):
        self.count += step
        return self.count

    def double_step(self):
        self()
        return self()


class CallTracker:
    def __init__(self, func):
        functools.update_wrapper(self, func)
        self.func = func
        self.calls = 0

    def __call__(self, *args, **kwargs):
        self.calls += 1
        return self.func(*args, **kwargs)


@CallTracker
def greet(name):
    return f"Hello, {name}!"


# 1.2 Dispatch by name
class CommandRouter:
    def task_one(self):
        return "Done 1"

    def task_two(self):
        return "Done 2"

    def run_all(self):
        return [m() for n, m in inspect.getmembers(self, inspect.ismethod)
                if n.startswith("task_")]

    def cmd_deploy(self, env, force=False):
        return f"Deploying to {env} (force={force})"

    def execute(self, cmd_name, **kwargs):
        method = getattr(self, f"cmd_{cmd_name}")
        params = inspect.signature(method).parameters
        return method(**{k: v for k, v in kwargs.items() if k in params})

    def __getattr__(self, name):
        if name.startswith("api_"):
            return lambda *args: f"Dynamic route: {name[4:]} with {args}"
        raise AttributeError(name)


# 1.3 Registry and singleton
class PluginBase:
    registry = {}

    def __init_subclass__(cls, plugin_name=None, **kwargs):
        super().__init_subclass__(**kwargs)
        cls.registry[plugin_name or cls.__name__.lower()] = cls


class AuthPlugin(PluginBase, plugin_name="auth"):
    pass


class SingletonMeta(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]


class Database(metaclass=SingletonMeta):
    pass


# 1.4 Validating and caching descriptors
class PositiveNumber:  # data descriptor
    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, instance, owner=None):
        return self if instance is None else getattr(instance, self.private_name, 0)

    def __set__(self, instance, value):
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError(f"{self.private_name[1:]} must be positive.")
        setattr(instance, self.private_name, value)


class LazyProperty:  # non-data descriptor
    def __init__(self, func):
        self.func = func

    def __set_name__(self, owner, name):
        self.attr_name = name

    def __get__(self, instance, owner=None):
        if instance is None:
            return self
        value = self.func(instance)
        instance.__dict__[self.attr_name] = value  # later reads skip __get__
        return value


class OrderItem:
    price = PositiveNumber()
    quantity = PositiveNumber()

    def __init__(self, price, quantity):
        self.price, self.quantity = price, quantity

    @LazyProperty
    def total(self):  # cached: does not update if price changes
        return self.price * self.quantity


# 1.5 Method binding
class Greeter:
    def hello(self):
        return "hi"


# 1.6 Cooperative inheritance
class Base:
    def execute(self):
        return "Base"


class LoggingMixin(Base):
    def execute(self):
        return "[LOG] " + super().execute()


class AuthMixin(Base):
    def execute(self):
        return "[AUTH] " + super().execute()


class Service(LoggingMixin, AuthMixin):
    pass
