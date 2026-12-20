# Verification log

What has been run, and on what.

## The author's testing
Mike Listrom ran everything in the guide on Python 3.12-3.14, PyTorch 2.11-2.16, pymemcache 4.0.0, lz4 4.4.5, Django 6.1.4 and Memcached 1.6.24. The numbers in the guide's tables come from those runs.

## Independent re-run of this repo's tests

21 tests, all passing, in a clean environment.

Python 3.12.3, PyTorch 2.16.0 (CPU), pymemcache 4.0.0, lz4 4.4.5, Django 6.1.4, Memcached 1.6.24 (started with `-m 256 -I 8m -c 1024`), pytest 9.2.0.

| Guide claim | Section | Test |
|---|---|---|
| Every Part 1 example behaves as printed | 1.1 to 1.6 | `tests/test_object_model.py` |
| Slotted instances have no `__dict__` and block new attributes | 2.1 | `tests/test_slots_cache.py` |
| Slotted dataclass survives pickle at `HIGHEST_PROTOCOL` | 2.2 | `tests/test_slots_cache.py` |
| Protocol 0 fails on slotted classes without `__getstate__` | 2.2 | `tests/test_guide_claims.py` |
| JSON serde round-trips with one flag per type | 2.2 | `tests/test_slots_cache.py` |
| Pickle and JSON clients round-trip through a live server | 2.2 | `tests/test_slots_cache.py` |
| Django object serde works | 2.3 | `tests/test_guide_claims.py` |
| Django path serde does not (see ERRATA.md) | 2.3 | `tests/test_guide_claims.py` |
| Cache hit returns the identical random tensor | 3.1 | `tests/test_tensor_cache.py` |
| Dataset falls back when the cache is down | 3.1 | `tests/test_tensor_cache.py` |
| Namespaces keep datasets apart | 3.1 | `tests/test_tensor_cache.py` |
| Oversize item raises with `noreply=False`, is dropped silently otherwise | 3.1 | `tests/test_guide_claims.py` |
| 2-process DDP run completes and rank 0 saves `model.pt` | 4.1 | `tests/test_ddp.py` |

## Benchmarks reproduced (Python 3.12.3, one sandbox machine)
- Slots: 10.4 MB regular vs 7.2 MB slotted for 100,000 instances, matching the guide's Python 3.12.3 column.
- Compression on a 3x224x224 float32 tensor: zlib level 1 gave 0.93 of original size on random data and 0.62 on smooth data at 12 to 16 ms; lz4 gave about 1.00 at 0.2 to 0.3 ms. These fall inside the guide's ranges.

## Scope of the independent re-run
It used one Python and one PyTorch version, and the CPU (Gloo) path for DDP. It is a second check on the guide's claims, not a replacement for the author's testing above.
