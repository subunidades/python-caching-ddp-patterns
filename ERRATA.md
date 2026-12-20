# Errata

Corrections to the guide.

## Edition 1
No errors found. Every claim tested so far holds (see VERIFICATION.md).

### Retracted entry
An earlier version of this file said the section 2.3 rule about serializer paths was wrong. That was a mistake. The guide's rule concerns a path under the `serializer` key, and it is correct: Django ignores that key without error (`tests/test_guide_claims.py::test_django_serializer_key_is_ignored`).

### Related trap, not an error in the guide
A path string passed as `serde` (not `serializer`) is a different case. It raises `AttributeError`, or with `ignore_exc` on, silently caches nothing. Pass a serde object. Test: `test_django_serde_path_string_fails`.

## Reporting an error
Open an issue with your Python, PyTorch, Django, pymemcache and Memcached versions and the full traceback.
