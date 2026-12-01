# A spectral limit for a dynamically screened pairing onset

[Davis Rens](https://github.com/davrens101) · SuperMatics Inc. · [ORCID 0000-0001-5839-5197](https://orcid.org/0000-0001-5839-5197) · Version 1.0.0

## Plain-language summary

This paper analyzes a specified mathematical model of pairing with dynamic Coulomb screening. It proves that the model's linear onset approaches one certified scale as the parameter $D$ grows, uniformly over every finite positive plasma energy, even when that energy grows or oscillates with $D$. The result includes an exact-rational interval for the limiting scale and a finite-parameter onset ceiling. The model varies plasma energy independently of the screening wave number, so the result is not a physical jellium trajectory and does not predict a measured material transition.

### Key figure

![Exact-rational interval enclosing the model's limiting spectral scale](paper/figures/spectral-limit-bracket.png)

### Results at a glance

| Result | Scope | Status |
|---|---|---|
| Uniform onset | Every finite $P>0$; $P$ varies independently of $k_{\rm TF}(D)$ | proved |
| Limiting spectral threshold | Exact-rational enclosure of $s_*$ | certified |
| All-plasma onset ceiling | Every $D\ge1$ and finite $P>0$ | proved |
| Fixed-ratio compression | Canonical frequency compression at fixed $P=\lambda D^2$ | proved |
| Finite-$D$ monotonicity and fixed-$D$ large-$P$ limit | Not established | open |


- Preprint: [PDF](paper/dynamically-screened-spectral-limit.pdf) · [DOI 10.5281/zenodo.24694259](https://doi.org/10.5281/zenodo.24694259)
- Replay supplement: [DOI 10.5281/zenodo.24694267](https://doi.org/10.5281/zenodo.24694267)
- Research record: <https://supermatics.io/research/dynamically-screened-spectral-limit>

## What the paper proves

This is a mathematical family with plasma energy varied independently of the screening wave number. For the specified full-band linearized pairing equation on the free-initialized normal branch, the linear onset energy divided by `D²` converges uniformly over all finite positive plasma energies to the unique zero of the top eigenvalue of an explicit self-adjoint operator. This covers unbounded or oscillatory plasma-to-`D²` ratios. The zero lies strictly between `131117/2500000` and `131119/2500000`. Norm-resolvent convergence is stated for the canonical frequency compression at fixed positive quadratic plasma ratio, not for the full signed operator. The result does not describe a physical jellium trajectory or a measured or predicted transition of any material.

## Replay the finite certificate

```sh
python -I -B replay/replay.py
```

The script uses only the Python 3 standard library. Do not use `-O` or `-OO`. Exit 0 means the finite certificate checks completed. Output rows `0` to `7` report the exact rational endpoints, Rayleigh numerator, tail coercivity bound, coarse off-diagonal norm bound, minimum first-section LDL pivot, and lower and upper π bounds, respectively. The two in-house witness vectors in the script are also printed in the manuscript. Floating-point calculations selected the witnesses; the script uses exact rational arithmetic to verify the finite inequalities. The paper supplies the analytic tail estimates, infinite-dimensional comparison and onset proof. The script does not replay those arguments or use an external dataset. The private process-observer test harness is not part of this supplement.

## Disclosures and licensing

AI agents generated the proofs, code and drafts under D. Rens' direction, and separate AI agents carried out the independent reviews. This preprint has not been peer reviewed.

The replay code and its embedded witness vectors are released under Apache-2.0 (`LICENSE`). The manuscript under `paper/`, including the PDF, is released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
