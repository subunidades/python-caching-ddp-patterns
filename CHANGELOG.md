# Changelog

## 1.0.2
- `docker-compose.yml` now uses Memcached's default item limit, matching the guide's tests.

## 1.0.1
- Added a pytest suite (22 tests) covering the guide's examples and claims. Run against the author's testing environments; see VERIFICATION.md.
- Added tests that pin specific guide claims (`tests/test_guide_claims.py`).
- Added a note on a related Django trap: a path string given as `serde` fails (see ERRATA.md).
- Added VERIFICATION.md, ERRATA.md, CONTRIBUTING.md.

## 1.0.0
- First edition. Code for all 12 sections, tests, benchmarks, Docker Compose for Memcached.
