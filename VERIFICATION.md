# Verification log

Everything in the guide was run by the author. This file records where. Scripts and expected output are in the guide's Testing Record (Part 5).

## Environments
- **Sandbox:** Python 3.12.3, Memcached 1.6.24, PyTorch 2.16.0, pymemcache 4.0.0, lz4 4.4.5, Django 6.1.4.
- **GitHub Codespaces** (CPU, run by hand on an iPad): Python 3.14.2, PyTorch 2.16.0+cpu, pymemcache 4.0.0, lz4 4.4.5, Django 6.1.4, Memcached 1.6.24.
- **GPU run:** Kaggle notebook, Python 3.13.16, PyTorch 2.11.0+cu130 (CUDA 13.0), 2 x Tesla T4, nccl backend.

## What was run where
| Item | Run in |
|---|---|
| Examples in Parts 1 and 2, Django serializer | Sandbox and Codespaces |
| Examples 1.5 and 2.1 | Sandbox and Codespaces |
| DDP script, 1 and 2 CPU processes (gloo) | Sandbox and Codespaces; loss values identical |
| DDP script, 2 GPU processes (nccl) | Kaggle; loss 1.8191 falling to 0.0013, identical to the CPU runs |
| Model saved by rank 0 | Sandbox, Codespaces and Kaggle |
| Memory and pickle measurements (2.1) | Sandbox and Codespaces |
| Cache dataset, server running and stopped | Sandbox and Codespaces |
| Oversized tensor (3 MB), DataLoader with 2 workers | Sandbox and Codespaces |
| Compression sizes and times (3.1) | Sandbox and Codespaces; sizes identical |
| Server item limit, float16 size, Django serializer path (2.3, 3.1) | Sandbox and Codespaces |
| Unslotted base class, weakref, update_wrapper (1.1, 2.1) | Sandbox and Codespaces |
| `set_epoch` changes the shuffle each epoch (4.1) | Sandbox |

## This repo's pytest suite (22 tests)
Written to cover the same examples and claims in one runnable suite. All 22 pass on the sandbox environment above (Python 3.12.3, PyTorch 2.16.0 CPU, live Memcached started with `-m 256 -c 1024`, the default item limit).

| Guide claim | Section | Test |
|---|---|---|
| Part 1 examples behave as printed | 1.1 to 1.6 | `tests/test_object_model.py` |
| Slotted instances have no `__dict__` and block new attributes | 2.1 | `tests/test_slots_cache.py` |
| Slotted dataclass survives pickle at `HIGHEST_PROTOCOL` | 2.2 | `tests/test_slots_cache.py` |
| Protocol 0 fails on bare slotted classes | 2.2 | `tests/test_guide_claims.py` |
| JSON serde round-trips; pickle and JSON clients work against a live server | 2.2 | `tests/test_slots_cache.py` |
| Django object serde works | 2.3 | `tests/test_guide_claims.py` |
| A `serializer` path is ignored without error | 2.3 | `tests/test_guide_claims.py` |
| A path given as `serde` fails (related trap) | 2.3 | `tests/test_guide_claims.py` |
| Cache hit returns the identical random tensor; fallback when the cache is down; namespaces stay apart | 3.1 | `tests/test_tensor_cache.py` |
| Oversize item raises with `noreply=False`, is dropped silently otherwise | 3.1 | `tests/test_guide_claims.py` |
| 2-process DDP run completes and rank 0 saves `model.pt` | 4.1 | `tests/test_ddp.py` |
