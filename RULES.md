# Rules cheat sheet

## Part 1. Python object model
- `obj()` runs `type(obj).__call__(obj)`. In class-based decorators call `functools.update_wrapper(self, func)`.
- Filter kwargs through `inspect.signature` before dispatching. `__getattr__` runs only when normal lookup fails: route known prefixes, raise `AttributeError` for the rest.
- `__init_subclass__` (3.6+) needs no metaclass. A metaclass `__call__` controls what `ClassName()` returns.
- Lookup order: data descriptor, `obj.__dict__`, non-data descriptor or class attribute, `__getattr__`, `AttributeError`.
- Data descriptor = defines `__set__` or `__delete__`. Non-data = only `__get__`. Cached values do not update when inputs change.
- Functions are non-data descriptors; `obj.method` is a bound method; assigning to `obj.method` overrides it for that instance only.
- The MRO lists each class once, subclasses first. `super()` follows `type(self).__mro__`. Every class in the chain must call `super()`.

## Part 2. `__slots__` and Memcached
- `__slots__` removes the per-instance `__dict__` and `__weakref__`; base classes must be slotted too; undeclared attributes cannot be added.
- Memcached stores bytes, so slots save no server memory.
- Pickle: trusted caches only, use `HIGHEST_PROTOCOL` (protocol 0 fails on bare slots). JSON: one flag per type. Put a version in the key.
- Django: pass a serde *object* as `serde` in `OPTIONS`. A `serializer` path is ignored without error.
- Related trap: a path string given as `serde` is not ignored. It raises `AttributeError`, or with `ignore_exc` nothing is ever cached.

## Part 3. Caching PyTorch tensors
- Create the client inside `__getitem__` so each DataLoader worker owns its connection.
- Unique namespace per dataset and transform.
- Catch `OSError` and `MemcacheError`; use `noreply=False` so rejected items raise.
- A stalled server adds up to the timeout to every read and write. Monitor outages.

## Part 4. DDP
- `torchrun --nproc_per_node=N train.py`, one process per GPU.
- `sampler.set_epoch(epoch)` every epoch.
- Save from rank 0 only.
