# Echo-limited quantum transfer

**How fast can two nodes move a qubit through a line when neither can emit arbitrarily fast?** In a lossless, dispersionless link with one-way flight time $`t_0`$ and maximum population decay rate $`\kappa`$ at each end, the answer has a sharp threshold.

```math
\boxed{\text{Perfect transfer by }5t_0
\quad\Longleftrightarrow\quad \kappa t_0\ge\log 2.}
```

An empty receiver reflects the front of a pulse. That returning field can empty the sender, and a final forward flight delivers the last amplitude. Before the return arrives, the receiver must build enough amplitude to finish the transfer. Bounding both ends fixes the shortest possible pulse.

| Peak rate times flight time $`\kappa t_0`$ | Minimum time in flights |
|---|---:|
| Below $`\log 2`$ | More than 5, exact value open |
| $`\log 2`$ | 5 |
| 1 | 3.768079 |
| 2 | 3.164689 |
| 5 | 3.012071 |

The table rounds the [exact law](science/speed.md). At large $`\kappa t_0`$ the excess time obeys

```math
T_{\min}-3t_0\sim\frac{e^{-\kappa t_0/2}}{\sqrt 2\,\kappa}.
```

[Deng et al.](references/RELATED_WORK.md#deng) established the strict three-flight limit and a necessary margin using the sender rate. The two-port result here gives the finite optimum at and above threshold, controls that attain it, and the minimum time-integrated population in the line for every feasible deadline through five flights. **At threshold, one third of the energy must return**, giving an integrated population of $`5t_0/3`$.

![Sender, in-flight and receiver populations over five flights at threshold](science/threshold.svg)

*At threshold the sender empties at four flights. The receiver collects the last field one flight later. The orange area is the [integrated population](science/pulses.md#the-five-flight-example) in units of one flight.*

## Read the science

- [Model and exact reduction to powers](science/model.md) · Why complex phases cannot beat real controls in this model.
- [Speed limit](science/speed.md) · How the two halves of one echo bound one another.
- [Optimal pulses](science/pulses.md) · Compute the forward field, return field and signed couplings.
- [Minimum residence](science/residence.md) · Trade a longer deadline for less time in the line, including [longer windows](science/longer.md).
- [Prior work and scope](references/RELATED_WORK.md) · [Learning guide](learning/README.md) · [Reading routes](llms.txt)

## Reproduce the results

With Python, NumPy and SciPy installed, run these commands from the repository root.

```bash
python3 tests/transfer.py 1
python3 tests/transfer.py
python3 tests/residence.py
python3 tests/residence.py --deadline 1 5
```

The first command solves the unit-rate example. The middle two check propagation and the optimization formulas. The last finds the minimum occupation at the same rate if five flights are available. The [verification guide](verification/README.md) explains the tolerances and limitations.

## Scope

The result concerns coherent transfer of vacuum and one excitation with the line returned to vacuum. It allows variable coupling phase and bounded detuning. The pulses need no measurements. The model places a cap on the rate and allows sharp switching. Dispersion, finite mode cutoffs, control bandwidth and attenuation can change the answer. The minimum time beyond the first echo window at weak coupling remains open.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
