# From one leaking cavity to two perfectly matched nodes

Start with **A. A. Clerk, M. H. Devoret, S. M. Girvin, F. Marquardt and R. J. Schoelkopf, [Introduction to Quantum Noise, Measurement and Amplification](https://arxiv.org/abs/0810.4729v2)**, arXiv version 2 (2010). Two short selections suffice.

1. [Appendix C.1, p. 61](https://arxiv.org/pdf/0810.4729v2#page=61) separates incident and reflected waves on a transmission line. Follow a wave away from one port and identify which way it travels.
2. [Appendix E.2, pp. 73–75](https://arxiv.org/pdf/0810.4729v2#page=73) develops the driven cavity. Compare Eqs. (E37) and (E39) on p. 75. One equation relates incoming and outgoing fields. The other says how the mode changes.

## Translate one port

| Review | This problem | What changes |
|---|---|---|
| Cavity annihilation operator | Excitation amplitude $`a`$ | Take vacuum-to-one-excitation matrix elements of a passive linear equation. |
| Incoming and outgoing operators | Field envelopes $`j,o`$ | Their squared magnitudes are probability fluxes. |
| Constant rate in the review | $`\kappa\lvert\lambda\rvert^2`$ in physical units | The fixed scale $`\kappa`$ caps a tunable rate at each end. |
| Cavity frequency | Scaled detuning $`\delta`$ | Work in a rotating frame and measure time in inverse peak rates. |

For one port with zero input, unit scaled rate and zero detuning, the mode amplitude falls as $`e^{-u/2}`$. The surviving probability is $`e^{-u}`$. Integrating the outgoing flux to time $`u`$ gives $`1-e^{-u}`$. At $`u=\log 2`$ exactly half remains.

Why is that observation insufficient for two ports? It says how fast one free emitter can lose probability. It says nothing about whether the initially empty receiver can store it, or whether a reflected wave can return before the sender must be empty.

## Close the line

Use the [delayed equations](../science/model.md#retarded-clocks-and-closure). Launch a field at time zero. Its first possible arrival times are $`L`$ at the receiver, $`2L`$ back at the sender, and $`3L`$ again at the receiver. One further round trip takes the time to $`5L`$. The input–output review supplies the local physics. The delayed connection, terminal vacuum and rate optimization are additional steps.

Test your intuition at $`L=\log 2`$. On the first retarded interval the sender and receiver populations end equal. They sum to only two thirds, because the return has taken one third. These populations refer to two different lab times. Use the [residence calculation](../science/residence.md) to recover the integrated line population.

Continue with the [30 milestones](milestones.md), or jump to the [matching pulses](../science/pulses.md). The [verification guide](../verification/README.md) connects the examples to the differential equations.
