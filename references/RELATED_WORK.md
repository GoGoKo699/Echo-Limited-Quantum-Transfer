# Relation to prior work

[Main result](../README.md) · [Bibliography](sources.bib) · [Starting point for study](../learning/README.md)

## Deng

Xiang Deng and colleagues, [Unified Framework for Quantum State Transfer through Multimode Channels](https://arxiv.org/abs/2612.33283v1), is the closest comparison. We use the [ideal delay limit in Appendix C](https://arxiv.org/pdf/2612.33283v1#page=21). We take the dynamics in (C4), flux balance, the strict three-transit bound and the occupation identity (15) from that work. The [model](../science/model.md) derives the needed relations in scaled variables.

Their Eq. (C9) is necessary for a short return window. With $`s=\kappa(T-3t_0)`$ and $`L=\kappa t_0`$, it reads

```math
2\sinh(s/2)\ge e^{-L}.
```

It uses the sender's peak rate and receiver passivity. It allows a margin on the scale of $`e^{-L}`$. It does not assert that such a margin is attainable. Appendix C.3 and Table III construct particular smooth protocols with growing peak coupling. A sufficient peak for one family and a necessary peak for arbitrary controls answer different questions.

Here both rates have the same cap. In the interval between creating and receiving the echo, both nodes restrict the same forward power. The [weighted bound](../science/speed.md) relates its two ends, and [matching pulses](../science/pulses.md) attain the result. The scale is $`e^{-L/2}/\sqrt 2`$. Optimizing the whole returning waveform also yields a [minimum occupation](../science/residence.md) for each feasible deadline through five flights. Our controls permit abrupt switching. The finite-mode results in the earlier work have a different propagation law, so this threshold need not hold at finite mode cutoff.

## Pulse shaping and coherent echoes

- [Korotkov (2011)](https://arxiv.org/abs/1103.0592v3) develops high-efficiency microwave transfer using tunable coupling and destructive interference. The analysis estimates the effect of repeated reflection while neglecting it in the main efficiency calculation.
- [Sete, Mlinar and Korotkov (2015)](https://arxiv.org/abs/1411.7103) develop robust tunable couplers and reflection cancellation. The rising and falling exponentials used for the middle interval here reflect this familiar matching mechanism. Finite initial and terminal amplitudes here are determined jointly by a returning wave.
- [Jiang, Barahona-Pascual and García-Ripoll (2026)](https://arxiv.org/abs/2603.19064v2) analyze coherent echoes in short links using delay equations and compare transfer protocols. [Chen, Yang and Gröblacher (2026)](https://arxiv.org/abs/2603.25264v1) study high-fidelity multimode transfer with two pulse parameters. Optimizing fidelity within a control family does not bound the exact transfer time over the full admissible class.

## Reading the comparison

The key distinctions are the terminal vacuum requirement, coherent feedback, peak rates at both ports and the ability to switch without a slew limit. The results make no claim about the best approximate fidelity with losses, the optimal number of modes in a finite resonator, or the fastest transfer past five flights. The comparison is limited to the models and results above.
