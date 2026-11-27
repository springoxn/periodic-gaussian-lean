# Periodic massive Gaussian field: Lean replay

This is the formal companion to YJ ZHENG's manuscript *The periodic massive Gaussian field at the Sobolev threshold: a symmetric Nyquist lift*. The artifact verifies the full-sequence weak limit on the weighted Fourier Hilbert carrier and the identification of all finite joint marginals by the massive resolvent. The manuscript's quantitative coupling bound and critical non-tightness are not formalized here. This repository is a software artifact, not a claim of peer review or third-party reproduction.

## Replay

Use Linux with Git, Elan, Bash, and Python 3. The toolchain and full dependency graph are pinned by `lean-toolchain` and `lake-manifest.json`. Mathlib's cache is optional but substantially reduces build time:

```sh
lake exe cache get
bash replay.sh
```

The script verifies `SHA256SUMS`, builds the endpoint and its import closure, elaborates `EndpointContract.lean`, and verifies the two normalized signatures and exact transitive axiom sets. The complete transcript, including the exit code, is written to `replay.log`. The expected axiom set for **each** endpoint is `Classical.choice`, `Quot.sound`, and `propext`; `sorryAx` and project-defined axioms are absent from those dependency closures.

| Lean declaration (namespace `Pphi2Clean.Continuum`) | Result |
| --- | --- |
| `optimalRegularityLift_weak_limit_existsUnique` | Whole-sequence weak convergence and unique limit |
| `optimalRegularityFiniteGaussianLimit_eq_resolvent` | Identification of the finite joint laws |

The artifact includes the project-local imports of this module, not the wider development or downloaded dependencies. See `LICENSE` and the preserved notices in the source files.
