# A delayed quantum link

[Overview](../README.md) · [Speed limit](speed.md) · [Pulses](pulses.md) · [Residence time](residence.md)

An excitation leaves a node, travels for time $`t_0`$ and encounters the other node. Whatever that node sends out comes back after another $`t_0`$. The last arrival must complete the transfer while **all radiation disappears from the line**. An empty receiver cannot cancel the leading edge of a finite pulse by interference. We will use that reflection deliberately.

## Dynamics and units

Use the ideal delay model of [Deng et al., Appendix C, Eq. (C4)](../references/RELATED_WORK.md#deng). There is one passive port per node, a single traveling channel in each direction, no direct coupling, no dispersion and no loss. The line starts in vacuum. There is no measurement, extra injected field or auxiliary memory. Each port has population decay rate at most $`\kappa\gt0`$. Measure time in units of $`1/\kappa`$ and field amplitude in units of $`\sqrt\kappa`$. Write

```math
L=\kappa t_0,\qquad D=\kappa T .
```

At a node with excitation amplitude $`a`$, incoming field $`j`$ and outgoing field $`o`$, the scaled equations are

```math
\dot a=-(\mathrm i\delta+|\lambda|^2/2)a-\lambda^*j,
\qquad o=j+\lambda a,\qquad |\lambda|\le 1 .
```

The controls are bounded measurable complex couplings and bounded real detunings. Piecewise real couplings of either sign and zero detuning suffice below. We impose no slope or bandwidth constraint. Each input is the opposite output delayed by $`L`$, with unit propagation phase. Negative-time fields vanish. The single-excitation amplitudes start at $`(1,0)`$ and end at $`(0,1)`$ up to a known phase. The vacuum is fixed. Linearity then transfers a qubit encoded in vacuum and one excitation, even when correlated with a reference.

## An exact description by powers

Write $`X=|a|^2`$, $`P=|o|^2`$ and $`Q=|j|^2`$. The node equations imply

```math
X'=Q-P,\qquad (\sqrt P-\sqrt Q)^2\le X .
```

The first relation expresses conservation. The second follows from the reverse triangle inequality and the rate cap. It is convex in the three nonnegative variables since the geometric mean is concave.

**Realization lemma.** Conversely, take nonnegative powers and absolutely continuous nonnegative populations satisfying these relations almost everywhere, the delays and the given initial and final conditions. Choose all fields real and nonnegative and set

```math
a=\sqrt X,\qquad
\lambda=\frac{\sqrt P-\sqrt Q}{\sqrt X}\quad(X\gt0),
\qquad \lambda=0\quad(X=0).
```

On the positive set we get $`a'=-\lambda(\sqrt P+\sqrt Q)/2`$, precisely the node equation at zero detuning. At a zero the fields agree. To justify this on dark intervals, the sum of the two simultaneous populations and the integrated outgoing powers over the last transit is identically one by conservation. Thus $`X\le1`$, and $`\sqrt P\le\sqrt Q+1`$ bounds the fields on any finite time interval by induction over successive transits. Hence $`|X'|\le K\sqrt X`$ for some finite $`K`$. The functions $`\sqrt{X+\epsilon}`$ have uniformly bounded derivatives and converge uniformly to $`a`$. This makes $`a`$ Lipschitz, with derivative zero almost everywhere on its zero set. The controls solve the full equations. The power constraints lose no advantage from time-dependent phases.

## Retarded clocks and closure

Pair the sender at time $`u`$ with the receiver at time $`u+L`$. Call the populations $`A(u),B(u)`$ and the outgoing powers $`p(u),q(u)`$ in this order. For $`0\le u\le U=D-L`$ we have

```math
\begin{aligned}
A'&=q(u-2L)-p(u),& B'&=p(u)-q(u),\\
(\sqrt{p(u)}-\sqrt{q(u-2L)})^2&\le A(u),&
(\sqrt{q(u)}-\sqrt{p(u)})^2&\le B(u).
\end{aligned}
```

No excitation reaches the receiver before $`L`$. At the deadline the line must be empty. Since its population equals the outgoing energies in the last transit, both outputs vanish there. With zero sender output, the input is $`-\lambda a`$, so $`X'=|\lambda|^2X`$. Its terminal zero propagates backwards to the start of this last transit. The sender input also vanishes there. Consequently

```math
(A(0),B(0))=(1,0),\qquad (A(U),B(U))=(0,1),
\qquad \mathrm{supp}\,q\subseteq[0,U-2L].
```

The sender cannot empty by $`2L`$, since it receives no input before then and its population stays at least $`e^{-2L}`$. Thus $`D\gt3L`$. This causal argument is due to Deng et al. The retarded populations generally pertain to different physical times.

## Reversal and averaging

Reverse time and exchange the nodes. The transformed populations are $`B(U-u),A(U-u)`$, and the transformed powers are

```math
\tilde p(u)=p(U-u),\qquad
\tilde q(u)=q(U-2L-u).
```

Extend powers by zero. Substitution exchanges the two rate inequalities and preserves both balances and the endpoints. Average the original and transformed **powers and populations**. Convexity and the realization lemma give a feasible symmetric protocol for the same duration, preserving $`H=\int q(u)\,du`$. The initial controls may be asymmetric.

## Time spent in the line

Each emitted unit contributes one flight to the integrated line population. By the sender balance $`\int p=1+H`$. The physical occupation identity of [Deng et al., Eq. (15)](../references/RELATED_WORK.md#deng) follows by integrating the energies in flight,

```math
\mathcal A_{\rm ch}
=\int_0^T N_{\rm ch}(t)\,dt=t_0(1+2H).
```

This counts repeated passages. It is an exposure measure in the lossless model. A dissipative control optimum would require different dynamics. The [speed proof](speed.md) uses the first return to empty the sender. The [occupation proof](residence.md) optimizes how much must come back.
