# A spectral limit for a dynamically screened pairing onset

[Davis Rens](https://github.com/davrens101) · SuperMatics Inc. · [ORCID 0000-0001-5839-5197](https://orcid.org/0000-0001-5839-5197) · Version 1.0.0

## Plain-language summary

This paper analyzes a specified full-band continuum pairing model with dynamic Coulomb screening and a free-initialized normal branch. Here $D$ is the inverse Fermi-momentum parameter, $P>0$ is the positive plasma energy, $k_{\rm TF}(D)$ is the model's Thomas--Fermi screening wave number, and the background dielectric constant $\epsilon_b>0$ is fixed. Its linear onset energy $t_{\rm lin}$ approaches one certified scale uniformly over every finite positive $P$, even when $P/D^2$ grows or oscillates; the paper also proves a finite-parameter onset ceiling. The model varies $P$ independently of the screening wave number, so these results do not specify a physical jellium trajectory or predict a measured material transition.

### Key figure

![Exact-rational interval enclosing the model's limiting spectral scale](paper/figures/spectral-limit-bracket.png)

### Results at a glance

| Result | Conditions and scope | Status and location |
|---|---|---|
| Uniform onset | Fixed $\epsilon_b>0$; free-initialized normal branch; every finite $P>0$, independent of $k_{\rm TF}(D)$. For $D\ge D_{\rm unif}$, no nonzero bounded-gap solution exists at $t\ge B_{\rm unif}D^2$, with positive constants independent of $P$. | proved; onset divided by $D^2$ converges uniformly over finite $P>0$; Theorem 3 |
| Limiting spectral threshold | $s_*$ is the unique zero of the top spectral value; $131117/2500000<s_*<131119/2500000$ (width $1/1250000$). | certified; Theorem 1 |
| All-plasma onset ceiling | Fixed $\epsilon_b>0$; every $D\ge1$ and finite $P>0$; $t_{\rm lin}\le\max\{P,C_{\rm fix}D^2\}$ for the model-dependent constant $C_{\rm fix}$. | proved; Theorem 2 |
| Fixed-ratio compression | Fixed $\epsilon_b>0$ and $P=\lambda D^2$ for fixed $\lambda>0$; norm-resolvent result is only for the canonical frequency compression, not the full signed operator. | proved; onset limit and compression result; Theorem 6 |
| Bounded plasma | Fixed $\epsilon_b>0$; $0<P(D)\le\overline P<\infty$ with a common finite bound, including oscillatory sequences. | proved; convergence to $s_*$ uniformly under the stated bound; Theorem 4 |
| Growing plasma | Fixed $\epsilon_b>0$; $c\in[0,1/25)$ and $0<P(D)\le cD^2$ eventually, uniformly for common $c$ and start index; also for a common envelope $P(D)\le e(D)D^2$ with $e(D)\to0$. | proved; convergence to $s_*$ under the stated conditions; Theorem 5 |
| Finite-$D$ monotonicity and fixed-$D$ large-$P$ limit | Not established by this analysis. | open |


- Preprint: [PDF](paper/dynamically-screened-spectral-limit.pdf) (52 pages; SHA-256 `8df5e437d2fd2a8e24e5da218fe153d08b051c84114f13568f86cd7920685917`) · [DOI 10.5281/zenodo.24694259](https://doi.org/10.5281/zenodo.24694259)
- Replay supplement: [DOI 10.5281/zenodo.24694267](https://doi.org/10.5281/zenodo.24694267)
- Research record: <https://supermatics.io/research/dynamically-screened-spectral-limit>

## What the paper proves

This is a mathematical family with plasma energy varied independently of the screening wave number. For the specified full-band linearized pairing equation on the free-initialized normal branch, the linear onset energy $t_{\rm lin}$ divided by $D^2$ converges uniformly over all finite positive plasma energies to the unique zero $s_*$ of the top eigenvalue of an explicit self-adjoint operator. This covers unbounded or oscillatory plasma-to-$D^2$ ratios. The zero lies strictly between $131117/2500000$ and $131119/2500000$. Norm-resolvent convergence is stated for the canonical frequency compression at fixed positive quadratic plasma ratio, not for the full signed operator. The result does not describe a physical jellium trajectory or a measured or predicted transition of any material.

## Replay the finite certificate

```sh
python -I -B replay/replay.py
```

The script uses only the Python 3 standard library. Do not use `-O` or `-OO`. Exit 0 means the finite certificate checks completed. Output rows `0` to `7` report the exact rational endpoints, Rayleigh numerator, tail coercivity bound, coarse off-diagonal norm bound, minimum first-section LDL pivot, and lower and upper π bounds, respectively. The two in-house witness vectors in the script are also printed in the manuscript. Floating-point calculations selected the witnesses; the script uses exact rational arithmetic to verify the finite inequalities. The paper supplies the analytic tail estimates, infinite-dimensional comparison and onset proof. The script does not replay those arguments or use an external dataset. The private process-observer test harness is not part of this supplement.

## Disclosures and licensing

AI agents generated the proofs, code and drafts under D. Rens' direction, and separate AI agents carried out the independent reviews. This preprint has not been peer reviewed.

The replay code and its embedded witness vectors are released under Apache-2.0 (`LICENSE`). The manuscript under `paper/`, including the PDF, is released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
