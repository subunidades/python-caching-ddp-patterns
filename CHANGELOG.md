# Changelog

## 1.0.1
- Verified all examples and 13 guide claims on Python 3.12.3, PyTorch 2.16.0, pymemcache 4.0.0, lz4 4.4.5, Django 6.1.4, Memcached 1.6.24 (21 tests).
- Added tests that pin specific guide claims (`tests/test_guide_claims.py`).
- Errata: the section 2.3 Django serde rule corrected (see ERRATA.md).
- Added VERIFICATION.md, ERRATA.md, CONTRIBUTING.md, issue templates.
- CI matrix now pins PyTorch versions and installs Django.

## 1.0.0
- First edition. Code for all 12 sections, tests, benchmarks, Docker Compose for Memcached, CI.
