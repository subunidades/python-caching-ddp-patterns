# Errata

Corrections to the guide, found while building and testing this repo. Each entry says which edition it affects and whether it is fixed in the PDF.

## Edition 1

### Section 2.3, Django cache serializer: the "ignored without error" rule is only half right
**Guide says:** "A serializer path is ignored without error."

**Verified on Django 6.1.4, pymemcache 4.0.0:**
- With `"ignore_exc": True` (as in the guide's example), a path string for `serde` makes every `set` and `get` do nothing and return `None`. The failure is swallowed, so nothing is ever cached.
- With `ignore_exc` off, the first cache call raises `AttributeError: 'str' object has no attribute 'serialize'`.

**Corrected rule:** Pass a serde **object** in `OPTIONS`, not a path. A path breaks every call; `ignore_exc` hides the failure and you get a cache that never stores anything.

**Test:** `tests/test_guide_claims.py::test_django_serde_path_string_is_not_used`

**Status:** correct in the next PDF update (edition 1.1).

## Reporting an error
Open an issue using the "Guide error" template, with your Python, PyTorch, Django, pymemcache and Memcached versions.
