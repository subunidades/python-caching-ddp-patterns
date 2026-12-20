# Verification log

What has been run, on what, and what has not.

## Run and passing (21 tests)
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

## Not run by the author
- Python 3.13 and 3.14, and PyTorch 2.11 to 2.15. The guide reports them as tested; they have not been re-run for this repo.
- The Python 3.14.2 memory column in section 2.1.
- DDP on GPUs with NCCL. The tested path is Gloo on CPU.
