# The exact transfer time with one returning echo

[Delay model](model.md) · [Attaining pulses](pulses.md) · [Occupation](residence.md)

**Theorem.** Give each endpoint the same maximum population decay rate $`\kappa`$ in the [ideal port model](model.md). Let $`L=\kappa t_0`$. A transfer finishing by five one-way transits exists exactly when $`L\ge\log 2`$. In that regime the global minimum is

```math
T_{\min}=3t_0+2d/\kappa,\qquad
L=\mathcal L(d)=d+\log\frac{1+R(d)}{2R(d)} .
```

Here $`0\lt d\le\log 2`$ is unique. The formulas use natural logarithms. At weaker coupling every exact transfer requires more than five flights. We leave its minimum time open.

## Computing the ratio

Let $`d_0\simeq0.359304086`$ be the positive root of $`1-2d-2d^2-d^3/2=0`$. The parameter $`c`$ marks a switch in the pulse. The number $`r`$ is a receiver amplitude in the normalization of the [construction](pulses.md).

**Short return window**, $`0\lt d\le d_0`$.

```math
c=d,\qquad r=\frac{d-d^2/2}{1+d},\qquad R(d)=(r+d)^2 .
```

**Longer return window**, $`d_0\lt d\le\log 2`$. Solve for $`c\in[0,d_0)`$ and set

```math
\begin{aligned}
E&=e^{d-c}=2-2c-2c^2-c^3/2,\\
r&=\frac{1-c-c^2}{2+c},\\
R(d)&=E-1+\frac{Ec(4+c)}{2(2+c)} .
\end{aligned}
```

Indeed the derivative of $`c+\log(2-2c-2c^2-c^3/2)`$ is $`-c(c+3)(c+4)/(2E)`$. The branches agree at $`d_0`$. At $`d=\log 2`$ the second terminates with $`c=0`$, $`r=1/2`$ and $`R=1`$.

## Why two ends matter

By [closure and averaging](model.md#reversal-and-averaging) it suffices to consider symmetric powers. Any candidate by five flights has scaled duration $`3L+2d`$ with $`0\lt d\le L`$. Its retarded clock ends at $`U=2L+2d`$. The returning field can leave the receiver only in the first $`2d`$ units. It first reaches the sender at $`2L`$.

| Retarded time | Physical restriction |
|---|---|
| $`0\le u\le 2d`$ | The sender emits freely. The receiver builds amplitude and reflects some energy. |
| $`2d\le u\le 2L`$ | The sender receives no return and the receiver emits no reflection. |
| $`2L\le u\le U`$ | The return empties the sender. The last forward radiation is absorbed. |

In the middle interval, $`A+B=M=1-H`$ and $`B'=p\le\min(A,B)`$. At its midpoint $`A=B=M/2`$. The receiver's population can grow at most exponentially. If the interval has zero length, the midpoint equality still holds by reversal. Hence for $`Y=B(2d)/A(2d)`$,

```math
\frac{M}{2}\le B(2d)e^{L-d},
\qquad L\ge d+\log\frac{1+Y}{2Y}.
```

Here $`A(2d)\ge e^{-2d}`$ and the inequality requires positive $`B(2d)`$. We will bound $`Y\le R(d)`$ for $`d\le\log 2`$. The [optimal pulse](pulses.md) attains this and saturates the middle growth bound. For a longer available middle interval one can idle with both ports off at the midpoint.

## Bounding both halves of the first interval

Fold the first interval about its center. For $`0\le t\le d`$ denote the populations of an arbitrary competitor by

```math
y=B(d+t),\qquad z=B(d-t),\qquad
P=p(d+t),\quad S=q(d+t)=q(d-t).
```

The early and late times share the same reflected power. Use the following **fixed** comparison amplitudes from the [attaining pulse](pulses.md), independent of the competitor,

```math
\begin{aligned}
h(t)&=\begin{cases}
(1-r-t)e^{-t/2}&t\le c,\\
e^{t/2-c}/(2+c)&t\gt c ,
\end{cases}\\
v(t)&=e^{-t/2}\int_t^d e^{w/2}h(w)\,dw .
\end{aligned}
```

We have $`v(0)=r`$, $`h\gt0`$ and $`v\gt0`$ until the endpoint. The early receiver constraint gives $`\sqrt{p(d-t)}\le\sqrt S+\sqrt z`$. Bounding the cross term by $`(v/h)S+(h/v)z`$ yields

```math
z'\ge -(v/h)S-(1+h/v)z,\qquad y'=P-S .
```

On $`0\le t\le c`$ put $`m=r+t`$. Here $`0\lt m\lt1`$. The late constraint implies $`P\le(\sqrt S+\sqrt y)^2\le S/(1-m)+y/m`$, or

```math
S\ge(1-m)P-(1/m-1)y .
```

## A weighted bound that the pulse attains

Choose weights $`\mu,\lambda`$ for this proof only. They cancel the terms in the unknown populations after differentiation.

```math
\mu=\frac{re^{t/2}}{v},\qquad
\lambda=\begin{cases}
re^t(1+t)/(r+t)&t\le c,\\
re^c(1+c)/(r+c)&t\gt c .
\end{cases}
```

Let $`\eta=\lambda-\mu v/h`$. Then $`\mu'=\mu(1+h/v)`$. Up to the switch,

```math
\eta=re^t\frac{1-2r-(1+r)t-t^2}{m(1-m)},
\qquad \lambda'=-\eta(1/m-1).
```

The numerator decreases and is nonnegative at $`c`$ by the two formulas for $`r`$. In the short case multiply the numerator at $`d`$ by $`1+d`$ to obtain the defining polynomial of $`d_0`$. In the longer case the numerator vanishes at $`c`$. Beyond that switch $`\lambda=\mu v/h`$, so $`\eta=0`$ and the late receiver bound need no longer be tight.

The derivative of $`\lambda y-\mu z`$ is bounded above by $`\lambda' y+\lambda P-\eta S`$. Substituting the late constraint while its weight is positive gives

```math
(\lambda y-\mu z)'\le W(t)P,\qquad
W(t)=\begin{cases}
re^t(2+t)&t\le c,\\
\lambda(c)&t\gt c .
\end{cases}
```

The sender has no incoming field yet. Thus $`P\le A(d+t)\le A(2d)e^{d-t}`$ by integrating $`A'\ge-A`$ backwards. Initially the weighted difference vanishes. As $`t`$ approaches $`d`$, $`v`$ vanishes linearly while $`z=O((d-t)^2)`$ by the [Lipschitz amplitude bound](model.md#an-exact-description-by-powers). Integrating gives

```math
\lambda(d)Y\le\int_0^d W(t)e^{d-t}\,dt .
```

Every weighted inequality is tight for the [constructed pulse](pulses.md). Its ratio is $`R(d)`$, proving the claimed bound for every competitor. In particular, allowing complex phases and detunings cannot lower the time.

## Inversion and threshold

The ratio increases from zero to one. On the short branch $`(\sqrt R)'=(4+2d+d^2)/(2(1+d)^2)\gt1`$. On the longer branch substitution and differentiation give $`R'=1+R+E^2/(2+c)^2`$ in the interior. Thus $`R'\gt R(1+R)`$ on both interiors, so $`\mathcal L'=1-R'/[R(1+R)]\lt0`$. The range of $`\mathcal L`$ runs from infinity down to $`\log 2`$.

For $`L\lt\log 2`$, any attempt through five flights has $`d\le L`$ and would require $`L\ge\mathcal L(d)\ge\log 2`$. For $`L\ge\log 2`$ take the unique inverse. It obeys $`d\le L`$. The matching pulse exists and a shorter transfer would contradict the bound at a smaller $`d`$. This comparison excludes all faster controls, since longer windows with several returns cannot finish earlier.

## Large rates

Writing $`s=2d`$ gives $`R=s^2(1-3s/4+O(s^2))`$ on the first branch. Since $`e^{-L}/2=e^{-s/2}R/(1+R)`$, inversion yields

```math
\kappa(T_{\min}-3t_0)
=\frac{e^{-L/2}}{\sqrt 2}+\frac{5}{16}e^{-L}+O(e^{-3L/2}).
```

The leading scale reflects two small amplitudes. The receiver builds an amplitude of order $`s`$ from the first pulse. By reversal the sender must remove an amplitude of the same order. Their populations of order $`s^2`$ must each connect to an order-one population at the midpoint. This changes the exponent relative to the scale allowed by the [sender-only estimate](../references/RELATED_WORK.md#deng).
