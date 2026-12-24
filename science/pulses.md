# How to generate the fastest pulse

[Model](model.md) · [Optimality proof](speed.md) · [Numerical implementation](../tests/transfer.py)

An empty receiver initially reflects. We prescribe a symmetric returning field, build the first half of the transfer and then exchange the ports in reverse order. All controls can be set in advance. There is no need to measure the photon.

## First interval

Determine $`d,c,r,R`$ from the [speed formula](speed.md#computing-the-ratio). The scaled retarded clock $`u`$ pairs the sender with a receiver one flight later. Temporarily use units of energy such that $`A(d)=1`$. For $`0\le t\le d`$ set

```math
\begin{aligned}
a(t)&=e^{-t/2},\\
h(t)&=\begin{cases}
(1-r-t)a(t)&t\le c,\\
e^{t/2-c}/(2+c)&t\gt c,
\end{cases}\\
v(t)&=e^{-t/2}\int_t^d e^{w/2}h(w)\,dw .
\end{aligned}
```

Here $`h`$ is the return amplitude at **both** $`u=d-t`$ and $`u=d+t`$. The two pieces meet since $`1-r-c=1/(2+c)`$ when $`c\lt d`$. Their integral gives

```math
v(0)=c(1-r)-c^2/2+\frac{e^{d-c}-1}{2+c}=r .
```

The last equality is precisely the matching condition on each branch. On the early half take

```math
\sqrt{B(d-t)}=v(t),\quad \sqrt{p(d-t)}=h(t)+v(t),
\quad A(d-t)=1+\int_0^t(h+v)^2\,dw ,
```

where the last integrand is evaluated at $`w`$. Because $`v'=-h-v/2`$, the receiver balance holds and $`v(d)=0`$ gives the empty initial receiver. Its coupling is at the cap. The forward amplitude starts at one at the fold and decreases with $`t`$, since $`h'\le h/2`$. The early sender population is at least one in these units.

On the late half the sender runs at the cap, $`\sqrt{A(d+t)}=\sqrt{p(d+t)}=a(t)`$. Set

```math
B(d+t)=
\begin{cases}
(r+t)^2e^{-t} & t\le c,\\
(r+c)^2e^{-c}+\displaystyle\int_c^t(a^2-h^2)\,dw & t\gt c .
\end{cases}
```

This joins at the fold and has derivative $`a^2-h^2`$ throughout. Before the switch, $`a-h=\sqrt B`$. After it, $`h/a=e^{t-c}/(2+c)\le1`$. Hence $`B`$ increases while $`a-h`$ decreases to a nonnegative value. The receiver can reduce its rate. Evaluating the integral gives

```math
\frac{B(2d)}{A(2d)}=e^d B(2d)=R(d).
```

These equalities also explain saturation in the [weighted proof](speed.md#a-weighted-bound-that-the-pulse-attains). The early bound uses exactly the ratio $`v/h`$, the late bound uses $`\sqrt B/a=r+t`$ while active, and the sender has $`A(d+t)=A(2d)e^{d-t}`$.

## Middle and final intervals

Divide all powers and populations by the constructed $`A(0)`$, and amplitudes by its square root. Now $`M=A(2d)+B(2d)=1-H`$. Use $`q=0`$ after $`2d`$. Through the midpoint $`L+d`$, use

```math
B(u)=B(2d)e^{u-2d},\qquad A(u)=M-B(u),\qquad p(u)=B(u).
```

The deadline equation gives $`B(L+d)=M/2`$. Finish the middle interval by symmetry with $`p=A`$. At threshold the entire middle interval has length zero.

For $`2L\le u\le U=2L+2d`$, choose $`p(u)=p(U-u)`$, $`A(u)=B(U-u)`$, $`B(u)=A(U-u)`$ using the first interval on the right. The actual return incident on the sender is $`q(u-2L)=q(U-u)`$ by symmetry. This is why the time-reversed solution works without supplying an extra field. It ends at $`(0,1)`$, and with no outgoing power in the last physical transit the line is empty.

## Physical control signals

Read the square roots of the resulting powers with positive phase. In scaled units the two signed couplings are

```math
\lambda_A(u)=\frac{\sqrt{p(u)}-\sqrt{q(u-2L)}}{\sqrt{A(u)}},
\qquad
\lambda_B(u+L)=\frac{\sqrt{q(u)}-\sqrt{p(u)}}{\sqrt{B(u)}} .
```

Use zero at vanishing population and outside the prescribed intervals. Multiply by $`\sqrt{\kappa}`$ and divide the clocks by $`\kappa`$ to obtain physical amplitudes and times. These expressions are bounded by the [realization lemma](model.md#an-exact-description-by-powers).

At $`L=1`$ the solution has $`d\simeq0.384040`$, $`c\simeq0.349583`$. The last part of the receiver's first interval runs below its cap. The total time is about $`3.768079t_0`$. Use [the verification guide](../verification/README.md) to compute other examples.

## The five-flight example

Set $`L=d=\log 2`$. In physical normalization, write $`f=\sqrt p`$ and $`g=\sqrt q`$ on the retarded clock. Over the first interval the formulas reduce to

```math
\begin{aligned}
0\le u\le L:\quad & f^2=e^u/3,\qquad g^2=e^{-u}/3,\\
L\le u\le 2L:\quad & f^2=2/(3z),\qquad g^2=z/6,\quad z=e^{u-L}.
\end{aligned}
```

Each half returns energy $`1/6`$. At retarded time $`2L`$ both endpoint populations are $`1/3`$. In laboratory time this pairs the sender at two flights with the receiver at three flights. At the **same laboratory time**, two flights after launch, the receiver has reached only $`1/6`$, leaving $`1/2`$ in the line. Integrate the power balances for the first interval and reflect them for the last to recover the following curves.

![Populations on one laboratory clock](threshold.svg)

The area under the in-flight curve is $`5/3`$ in flight units. The [residence proof](residence.md) shows why every protocol meeting this deadline must incur at least that much occupation.
