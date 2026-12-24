# Reproducing the bounds

Use a recent Python 3 environment with NumPy and SciPy. All examples run from the repository root on a CPU. The scripts use analytic pulses with numerical quadrature, root finding and initial-value integration. They need no experimental data.

```bash
python3 -m pip install numpy scipy
python3 tests/transfer.py
python3 tests/residence.py
python3 tests/threshold.py
```

| Check | Expected observation | Logical scope |
|---|---|---|
| [Transfer](../tests/transfer.py) | Six rows, peak 1, largest error below 1e-10 | Integrates the actual delayed return using the first interval's outgoing field. Checks both populations, closure, the speed bound, a switch and the asymptotic expansion. |
| [Residence](../tests/residence.py) | 493 short and 10 long parameter pairs, then five inverse examples | Checks power balances, sampled rate caps, weighted inequalities, saturation and the special closed form. Residuals use unit floors and scale large terms as specified in the script. Tolerance 1e-10. |
| [Threshold figure](../tests/threshold.py) | Integrated population 1.66666666667 in flight units | Regenerates [the SVG](../science/threshold.svg) from the closed-form populations. Checks conservation, final transfer and area. |

## Try a deadline

```bash
python3 tests/transfer.py 1
python3 tests/residence.py --deadline 1 4
python3 tests/residence.py --deadline 1 5
python3 tests/residence.py 0.55 4
```

The first argument in the transfer solver is $`L=\kappa t_0`$. A value of 1 gives the minimum $`T/t_0\simeq3.768079`$. The next two commands use this same rate cap with deadlines of four and five flights. The smallest returned fractions $`H`$ are approximately 0.154600 and 0.084364. The physical exposure is $`t_0(1+2H)`$. The last command selects a pulse by its scaled half-width and penalty, then reports the corresponding rate and deadline.

The binary64 speed solver accepts positive $`L\le700`$. Below $`\log 2`$ it reports only the exclusion through five flights. The deadline calculator targets $`\log 2\le L\le10`$ and $`3\lt T/t_0\le5`$. Use unrounded inputs near the minimum. The scripts can reject parameters outside their bracketing or precision ranges. They do not provide interval-certified error bounds.

The [speed theorem](../science/speed.md) and [residence theorem](../science/residence.md) establish optimality for continuous time and arbitrary admissible controls. Finite examples can expose a wrong factor, sign, branch or normalization. They cannot prove the universal inequalities.
