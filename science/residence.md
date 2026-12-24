# Minimum time spent in the line

A fast pulse can reflect a substantial fraction of the excitation. How much reflection can we avoid if we allow more time for transfer?

Every returned unit of energy makes two additional traversals. In physical time the integrated population of the line for perfect transfer is therefore

```math
\mathcal A_{\mathrm{ch}}=t_0(1+2H),\qquad H=\int q(u)\,du.
```

This is the occupation identity of [Deng et al., Eq. (15)](https://arxiv.org/pdf/2612.33283v1), also derived in the [delay model](model.md). It quantifies exposure to propagation loss along the ideal trajectory. The dynamics here remain lossless.

We minimize this quantity **at a fixed deadline**. At the five-transit threshold $`L=d=\log 2`$, the answer below gives $`H=1/3`$ and $`\mathcal A_{\mathrm{ch}}=5t_0/3`$. With more time the optimal return pulse can change shape even when both ports have identical hardware limits.

## The target at the end of the first interval

Use equal peak rates scaled to one, $`L=\kappa t_0`$ and $`\kappa T=3L+2d`$, with $`0\lt d\le L`$. On the retarded clock the return power $`q`$ has support in $`[0,2d]`$. There the forward power $`p`$ and populations obey

```math
A'=-p,\qquad B'=p-q,\qquad
p\le A,\qquad (\sqrt p-\sqrt q)^2\le B .
```

Averaging the powers with their time-reversed, port-exchanged partners preserves feasibility and $`H`$, as in the [flux formulation](model.md). We can thus require $`q(2d-u)=q(u)`$ and a symmetric join across the middle interval. Put

```math
M=A(2d)+B(2d)=1-H,\qquad C=\tfrac12 e^{d-L},\qquad R_*=\frac{C}{1-C}.
```

Since $`A(2d)\ge e^{-2d}`$ in physical normalization, both $`M`$ and $`A(2d)`$ are positive. Starting from $`B(2d)`$, the receiver has time $`L-d`$ to reach $`M/2`$ with $`B'=p\le B`$. Thus every symmetric solution requires

```math
B(2d)\ge CM,\qquad R=\frac{B(2d)}{A(2d)}\ge R_* .
```

Equality suffices. Use $`p=B`$ up to the midpoint, then $`p=A`$ to complete the middle interval. Append the reversed first interval with the ports exchanged, as in the [pulse construction](pulses.md). We will minimize return energy over all first intervals meeting the inequality and attain the bound with equality.

## A closed form when the emitter has spare capacity

For all $`0\lt d\le L`$ define

```math
k(u)=\frac{e^{(2d-u)/2}+e^{u/2}}{2},\qquad
W=\int_0^{2d}k(u)^2\,du=\frac{e^{2d}-1+2de^d}{2}.
```

Then $`H\ge C/(W+C)`$. The minimum equals this bound whenever

```math
\sqrt C\left(1+\frac{k(2d)}{W}\right)\le\sqrt{1-C}.
```

To see this, divide powers and populations by $`M`$. Write $`h=\sqrt q`$ and $`b=\sqrt B`$ in these units. The receiver constraint gives $`\sqrt p\le h+b`$, hence $`b'\le h+b/2`$ almost everywhere, including the zero set by the amplitude regularity in the model. Since $`b(0)=0`$ and $`h`$ is symmetric,

```math
\sqrt C\le b(2d)
\le\int_0^{2d}e^{(2d-u)/2}h(u)\,du
=\int_0^{2d}k(u)h(u)\,du
\le\sqrt{W H/M}.
```

Take $`h=\sqrt C\,k/W`$, evolve $`b'=h+b/2`$ and send $`\sqrt p=h+b`$. This makes every bound tight. The forward amplitude increases because $`h'\ge-h/2`$. The sender population decreases to $`1-C`$, so the displayed endpoint test enforces its rate cap throughout. Restoring unit initial population gives the stated minimum.

At fixed positive $`d`$ and large $`L`$ this pulse is feasible and $`H_{\min}\sim e^{d-L}/(2W)`$. At a short deadline the emitter may be unable to generate its final rising edge. The next result handles that constraint.

## Exact frontier for short windows

For $`0\lt d\le\min(L,\log 2)`$ the following construction covers **every feasible deadline**. The [longer-window proof](longer.md) extends this result to all # Minimum time spent in the line

A fast pulse can reflect a substantial fraction of the excitation. How much reflection can we avoid if we allow more time for transfer?

Every returned unit of energy makes two additional traversals. In physical time the integrated population of the line for perfect transfer is therefore

```math
\mathcal A_{\mathrm{ch}}=t_0(1+2H),\qquad H=\int q(u)\,du.
```

This is the occupation identity of [Deng et al., Eq. (15)](https://arxiv.org/pdf/2612.33283v1), also derived in the [delay model](model.md). It quantifies exposure to propagation loss along the ideal trajectory. The dynamics here remain lossless.

We minimize this quantity **at a fixed deadline**. At the five-transit threshold $`L=d=\log 2`$, the answer below gives $`H=1/3`$ and $`\mathcal A_{\mathrm{ch}}=5t_0/3`$. With more time the optimal return pulse can change shape even when both ports have identical hardware limits.

## The target at the end of the first interval

Use equal peak rates scaled to one, $`L=\kappa t_0`$ and $`\kappa T=3L+2d`$, with $`0\lt d\le L`$. On the retarded clock the return power $`q`$ has support in $`[0,2d]`$. There the forward power $`p`$ and populations obey

```math
A'=-p,\qquad B'=p-q,\qquad
p\le A,\qquad (\sqrt p-\sqrt q)^2\le B .
```

Averaging the powers with their time-reversed, port-exchanged partners preserves feasibility and $`H`$, as in the [flux formulation](model.md). We can thus require $`q(2d-u)=q(u)`$ and a symmetric join across the middle interval. Put

```math
M=A(2d)+B(2d)=1-H,\qquad C=\tfrac12 e^{d-L},\qquad R_*=\frac{C}{1-C}.
```

Since $`A(2d)\ge e^{-2d}`$ in physical normalization, both $`M`$ and $`A(2d)`$ are positive. Starting from $`B(2d)`$, the receiver has time $`L-d`$ to reach $`M/2`$ with $`B'=p\le B`$. Thus every symmetric solution requires

```math
B(2d)\ge CM,\qquad R=\frac{B(2d)}{A(2d)}\ge R_* .
```

Equality suffices. Use $`p=B`$ up to the midpoint, then $`p=A`$ to complete the middle interval. Append the reversed first interval with the ports exchanged, as in the [pulse construction](pulses.md). We will minimize return energy over all first intervals meeting the inequality and attain the bound with equality.

## A closed form when the emitter has spare capacity

For all $`0\lt d\le L`$ define

```math
k(u)=\frac{e^{(2d-u)/2}+e^{u/2}}{2},\qquad
W=\int_0^{2d}k(u)^2\,du=\frac{e^{2d}-1+2de^d}{2}.
```

Then $`H\ge C/(W+C)`$. The minimum equals this bound whenever

```math
\sqrt C\left(1+\frac{k(2d)}{W}\right)\le\sqrt{1-C}.
```

To see this, divide powers and populations by $`M`$. Write $`h=\sqrt q`$ and $`b=\sqrt B`$ in these units. The receiver constraint gives $`\sqrt p\le h+b`$, hence $`b'\le h+b/2`$ almost everywhere, including the zero set by the amplitude regularity in the model. Since $`b(0)=0`$ and $`h`$ is symmetric,

```math
\sqrt C\le b(2d)
\le\int_0^{2d}e^{(2d-u)/2}h(u)\,du
=\int_0^{2d}k(u)h(u)\,du
\le\sqrt{W H/M}.
```

Take $`h=\sqrt C\,k/W`$, evolve $`b'=h+b/2`$ and send $`\sqrt p=h+b`$. This makes every bound tight. The forward amplitude increases because $`h'\ge-h/2`$. The sender population decreases to $`1-C`$, so the displayed endpoint test enforces its rate cap throughout. Restoring unit initial population gives the stated minimum.

At fixed positive $`d`$ and large $`L`$ this pulse is feasible and $`H_{\min}\sim e^{d-L}/(2W)`$. At a short deadline the emitter may be unable to generate its final rising edge. The next result handles that constraint.

## Exact frontier through the speed threshold

For $`0\lt d\le\min(L,\log 2)`$ the following construction covers **every feasible deadline**. \log 2\lt d\le L`$ using a positive lower limit for the search. The letter # Minimum time spent in the line

A fast pulse can reflect a substantial fraction of the excitation. How much reflection can we avoid if we allow more time for transfer?

Every returned unit of energy makes two additional traversals. In physical time the integrated population of the line for perfect transfer is therefore

```math
\mathcal A_{\mathrm{ch}}=t_0(1+2H),\qquad H=\int q(u)\,du.
```

This is the occupation identity of [Deng et al., Eq. (15)](https://arxiv.org/pdf/2612.33283v1), also derived in the [delay model](model.md). It quantifies exposure to propagation loss along the ideal trajectory. The dynamics here remain lossless.

We minimize this quantity **at a fixed deadline**. At the five-transit threshold $`L=d=\log 2`$, the answer below gives $`H=1/3`$ and $`\mathcal A_{\mathrm{ch}}=5t_0/3`$. With more time the optimal return pulse can change shape even when both ports have identical hardware limits.

## The target at the end of the first interval

Use equal peak rates scaled to one, $`L=\kappa t_0`$ and $`\kappa T=3L+2d`$, with $`0\lt d\le L`$. On the retarded clock the return power $`q`$ has support in $`[0,2d]`$. There the forward power $`p`$ and populations obey

```math
A'=-p,\qquad B'=p-q,\qquad
p\le A,\qquad (\sqrt p-\sqrt q)^2\le B .
```

Averaging the powers with their time-reversed, port-exchanged partners preserves feasibility and $`H`$, as in the [flux formulation](model.md). We can thus require $`q(2d-u)=q(u)`$ and a symmetric join across the middle interval. Put

```math
M=A(2d)+B(2d)=1-H,\qquad C=\tfrac12 e^{d-L},\qquad R_*=\frac{C}{1-C}.
```

Since $`A(2d)\ge e^{-2d}`$ in physical normalization, both $`M`$ and $`A(2d)`$ are positive. Starting from $`B(2d)`$, the receiver has time $`L-d`$ to reach $`M/2`$ with $`B'=p\le B`$. Thus every symmetric solution requires

```math
B(2d)\ge CM,\qquad R=\frac{B(2d)}{A(2d)}\ge R_* .
```

Equality suffices. Use $`p=B`$ up to the midpoint, then $`p=A`$ to complete the middle interval. Append the reversed first interval with the ports exchanged, as in the [pulse construction](pulses.md). We will minimize return energy over all first intervals meeting the inequality and attain the bound with equality.

## A closed form when the emitter has spare capacity

For all $`0\lt d\le L`$ define

```math
k(u)=\frac{e^{(2d-u)/2}+e^{u/2}}{2},\qquad
W=\int_0^{2d}k(u)^2\,du=\frac{e^{2d}-1+2de^d}{2}.
```

Then $`H\ge C/(W+C)`$. The minimum equals this bound whenever

```math
\sqrt C\left(1+\frac{k(2d)}{W}\right)\le\sqrt{1-C}.
```

To see this, divide powers and populations by $`M`$. Write $`h=\sqrt q`$ and $`b=\sqrt B`$ in these units. The receiver constraint gives $`\sqrt p\le h+b`$, hence $`b'\le h+b/2`$ almost everywhere, including the zero set by the amplitude regularity in the model. Since $`b(0)=0`$ and $`h`$ is symmetric,

```math
\sqrt C\le b(2d)
\le\int_0^{2d}e^{(2d-u)/2}h(u)\,du
=\int_0^{2d}k(u)h(u)\,du
\le\sqrt{W H/M}.
```

Take $`h=\sqrt C\,k/W`$, evolve $`b'=h+b/2`$ and send $`\sqrt p=h+b`$. This makes every bound tight. The forward amplitude increases because $`h'\ge-h/2`$. The sender population decreases to $`1-C`$, so the displayed endpoint test enforces its rate cap throughout. Restoring unit initial population gives the stated minimum.

At fixed positive $`d`$ and large $`L`$ this pulse is feasible and $`H_{\min}\sim e^{d-L}/(2W)`$. At a short deadline the emitter may be unable to generate its final rising edge. The next result handles that constraint.

## Exact frontier through the speed threshold

For $`0\lt d\le\min(L,\log 2)`$ the following construction covers **every feasible deadline**. D`$ below denotes a local switch parameter.

Divide powers and populations by $`A(2d)`$ so the sender ends the first interval at one. Fold about $`u=d`$, using $`0\le t\le d`$. Write $`y(t)=B(d+t)`$ and $`z(t)=B(d-t)`$. A candidate has late and early receiver amplitudes $`b=\sqrt y`$ and $`v=\sqrt z`$, and shared return amplitude $`h(t)=\sqrt{q(d\pm t)}`$. Define

```math
R_\alpha=b(d)^2,\qquad J_\alpha=\int_0^d h(t)^2\,dt.
```

The parameter $`\alpha\ge0`$ sets the penalty for return energy in the proof below. At $`\alpha=0`$ we recover the pulse maximizing $`R`$ in the [speed proof](speed.md). If $`R_*\gt R_0`$, transfer by this deadline is impossible. Otherwise choose any $`\alpha`$ giving $`R_\alpha=R_*`$. Then

```math
\boxed{H_{\min}=\frac{2J_\alpha}{1+R_\alpha+2J_\alpha}} .
```

The denominator is the initial sender population in these units. The two equal halves of the return pulse account for $`2J_\alpha`$.

### Compute the pulse

Let $`a_0=e^{d/2}`$, $`a(t)=a_0e^{-t/2}`$. The function $`a`$ is the largest possible sender amplitude at $`d+t`$ compatible with unit terminal population. Write $`h=aQ`$ and, up to the second switch, $`b=ax`$. Choose $`w\in[0,1/2]`$ by the scalar equation given below.

**I. Rising emission.** For $`\alpha\gt0`$ let $`\ell`$ be the first $`t\in[0,d]`$ satisfying

```math
e^t\left(w+\frac{t+2}{\alpha}\right)\ge1 .
```

If the test never succeeds take $`\ell=d`$. For $`\alpha=0`$ take $`\ell=0`$ and skip this piece. Up to $`\ell`$ use

```math
Q(t)=\frac{1+e^t}{\alpha},\qquad
x(t)=e^t\left(w+\frac{t+1-e^{-t}}{\alpha}\right).
```

**II. Both rates at the cap.** Start from the preceding $`x(\ell)`$, or from $`x(0)=w`$ when $`\ell=0`$. Continue with

```math
x(t)=x(\ell)+t-\ell,\qquad Q(t)=1-x(t).
```

End this piece at the first $`c\in[\ell,d]`$ with $`(1-x(c))(2+\alpha w+c)\le1`$. Take $`c=d`$ if there is no such point or if $`\ell=d`$.

**III. Reduced receiver rate.** If $`c\lt d`$, put $`D=2+\alpha w+c`$ and use

```math
Q(t)=\frac{e^{t-c}}{D},\qquad
b(t)^2=b(c)^2+\int_c^t\big(a(\xi)^2-h(\xi)^2\big)\,d\xi .
```

Ignore pieces of zero length. At an interior first switch $`x+Q=1`$. The second test starts at a product at least one. For $`\ell=0`$ this follows from $`w\le1/2`$, and for $`0\lt\ell\lt d`$ the product starts at $`1+e^{-\ell}`$. It decreases strictly throughout II, so at a second switch $`1-x=1/D`$. The formulas therefore join continuously. For $`c=0`$ use $`b(0)=a_0w`$.

**Join the two halves.** Solve

```math
w=\int_0^d Q(t)\,dt,\qquad
v(t)=e^{-t/2}\int_t^d e^{\xi/2}h(\xi)\,d\xi .
```

This makes $`v(0)=b(0)=a_0w`$ and $`v(d)=0`$. The early forward amplitude is $`\sqrt{p(d-t)}=h+v`$. The late one is

```math
f(t)=\sqrt{p(d+t)}=
\begin{cases}
b(t)+h(t) & 0\le t\lt\ell,\\
a(t) & \ell\le t\le d .
\end{cases}
```

When I fills the interval take its one-sided values for all functions at $`d`$. Values at isolated switches have no effect on the dynamics.

### Existence and continuity

For fixed $`\alpha`$ let $`\Phi(w)=\int_0^d Q(t)\,dt-w`$. The switches are continuous by the strict tests above, with their endpoints clipped to the interval. The integral stays continuous as a piece shrinks away. At $`\alpha=0`$ piece I is already absent for all sufficiently small $`\alpha`$. We have $`\Phi(0)\gt0`$. At $`w=1/2`$ one has $`Q(t)\le e^t/2`$ on every piece. Indeed, I can occur there only for $`\alpha\ge4`$, II has $`x\ge1/2`$, and III has $`D\ge2`$. Thus $`\Phi(1/2)\le(e^d-2)/2\le0`$.

For uniqueness, differentiate within each choice of active pieces. On II the partial derivative of $`x(t)`$ with respect to $`w`$ at fixed $`t`$ equals $`e^\ell`$. For an interior first switch this follows by differentiating $`e^\ell(\alpha w+\ell+2)=\alpha`$ and $`x(\ell)=1-(1+e^\ell)/\alpha`$. On an interior second switch,

```math
\frac{dc}{dw}=\frac{\alpha/D^2-e^\ell}{1-1/D^2}.
```

The boundary terms cancel by continuity of $`Q`$, giving

```math
\Phi'(w)=-1-(c-\ell)e^\ell
+\big(e^{d-c}-1\big)\frac{e^\ell-\alpha/D}{D-1}.
```

Omit the last term if $`c=d`$. Otherwise it is at most $`(2e^{-c}-1)e^\ell\le1`$, strictly below one for $`c\gt0`$. A switch at zero for III requires $`w=1/2`$ and $`\alpha=0`$. These piecewise derivative bounds also hold one-sided at transitions, so the root is unique. Continuity and uniqueness on a compact interval make it continuous in $`\alpha`$.

Consequently $`R_\alpha,J_\alpha`$ are continuous. At $`\alpha=0`$ the switches and amplitudes agree with the speed solution after scaling. For sufficiently large $`\alpha`$, the root $`w=(e^d-1+d)/\alpha`$ keeps I active throughout and $`R_\alpha\to0`$. Every required intermediate ratio therefore occurs. Strict monotonicity is unnecessary.

### The pulse respects both caps

The early receiver satisfies $`v'=-h-v/2`$ in the reversed clock. Up to $`c`$ direct differentiation gives $`b'=h+b/2`$, so the receiver runs at its cap on those pieces. On III, $`h/a=e^{t-c}/D\le1`$ because $`d\le\log 2`$. Thus $`b`$ is nondecreasing. At the switch $`a-h=b`$, and thereafter $`a-h`$ decreases while remaining nonnegative. This verifies $`|f-h|\le b`$.

Reconstruct the late sender population by backward integration,

```math
A(d+t)=1+\int_t^d f(\xi)^2\,d\xi .
```

From $`\ell`$ onward it equals $`a(t)^2`$. On I the forward amplitude increases since $`h'\ge-h/2`$ there. It ends at most at $`a(\ell)`$, while the sender amplitude is at least $`a(\ell)`$ throughout I. Finally $`h'\le h/2`$ on every piece, so $`h+v`$ is nonincreasing in the reversed clock, starting at $`f(0)`$. This verifies the sender cap on the early half as well.

### A bound for every competing pulse

Use the same normalization $`A(2d)=1`$ for a competitor and write $`P=p(d+t)`$, $`S=q(d+t)=q(d-t)`$. In the rest of the proof $`y,z`$ denote its populations. The amplitudes $`b,v,h`$ still refer to the constructed pulse.

The early receiver cap gives $`\sqrt{p(d-t)}\le\sqrt S+\sqrt z`$. Apply the weighted arithmetic-geometric mean inequality to the cross term to get

```math
y'=P-S,\qquad
z'\ge -\frac{v}{h}S-\left(1+\frac{h}{v}\right)z .
```

For the late receiver, $`\sqrt P\le\sqrt S+\sqrt y`$ gives for any $`0\lt m\lt1`$

```math
S\ge(1-m)P-(1/m-1)y .
```

Indeed, square the right side of the amplitude bound using weights $`1-m,m`$. Choose $`m=b/(b+h)=x/(x+Q)`$ on I and II. This equals $`x`$ only where $`x+Q=1`$. Both comparison inequalities are then tight on the proposed pulse wherever used.

For $`t\lt d`$ put $`\gamma=\alpha/a_0`$, $`\mu=e^{t/2}/v`$. Define weights

```math
\lambda(t)=
\begin{cases}
e^{-t/2}/b(t) & \text{I},\\
e^t(1+\alpha w+t)/(a_0 x(t))-\gamma & \text{II},\\
\lambda(c) & \text{III}.
\end{cases}
```

Use the continuous limits at switches. The first switch identity gives matching values, and $`\lambda(0)=\mu(0)=1/(a_0w)`$ even when II has zero length at $`c=0`$. Set $`\eta=\lambda+\gamma-\mu v/h`$. Direct substitution on I and II gives

```math
\mu'=\mu(1+h/v),\qquad
\lambda'=-\eta(1/m-1),\qquad
F=\lambda-\eta(1-m).
```

On I, $`\gamma h=e^{-t/2}+e^{t/2}`$ gives $`\eta=\lambda/(1-m)`$ and $`F=0`$. On II,

```math
\eta=\frac{e^t}{a_0}
\frac{(1-x)(2+\alpha w+t)-1}{x(1-x)},\qquad
a_0 F=e^t(2+\alpha w+t)-\alpha .
```

Both are nonnegative by the two switching tests. On III, $`\mu v/h=e^cD/a_0=\lambda(c)+\gamma`$, so $`\eta=0`$, $`\lambda'=0`$ and we set $`F=\lambda(c)\ge0`$. The same differential equation for $`\mu`$ continues to hold.

Combining the inequalities yields

```math
(\lambda y-\mu z)'-\gamma S
\le\lambda' y+\lambda P-\eta S
\le F P\le F e^{d-t}.
```

The last bound follows from $`P\le A(d+t)`$ and $`A'\ge-A`$ with $`A(2d)=1`$. Equality holds throughout for the constructed pulse. In particular, I has zero weight on the sender constraint, while III has zero weight on the late receiver constraint.

The initial difference vanishes because $`y(0)=z(0)`$. At the other end $`v(t)`$ vanishes linearly, since $`h(d)\gt0`$. The competitor has $`z(d)=0`$ and Lipschitz amplitude by the [model](model.md), so $`\mu z\to0`$. Write $`Y=y(d)`$ and $`J=\int_0^d S(t)\,dt`$. Integration gives

```math
\lambda(d)Y-\gamma J
\le \int_0^d F(t)e^{d-t}\,dt
=\lambda(d)R_\alpha-\gamma J_\alpha\ge0.
```

At $`\alpha=0`$ this bounds $`Y\le R_0`$ since $`\lambda(d)\gt0`$. For $`\alpha\gt0`$ and $`Y\ge R_\alpha`$ it gives

```math
J-J_\alpha\ge\frac{\lambda(d)}{\gamma}(Y-R_\alpha)
\ge\frac{J_\alpha}{1+R_\alpha}(Y-R_\alpha).
```

Hence $`J/(1+Y)\ge J_\alpha/(1+R_\alpha)`$. Restoring unit initial population gives the claimed lower bound on $`H=2J/(1+Y+2J)`$ whenever $`R_\alpha=R_*`$. If $`R_*=R_0`$, every competitor has $`Y\ge R_0\ge R_\alpha`$ for all positive $`\alpha`$ by the bound at zero. Taking $`\alpha\downarrow0`$ gives the endpoint result as well.

At $`d=L=\log 2`$ the solution has $`w=1/2`$, $`c=0`$, $`h(t)=e^{t/2}/\sqrt2`$. Thus $`R_0=1`$, $`J_0=1/2`$, and one third of the initial energy must return even for the best pulse. This gives the residence time quoted at the start.

[Extend the minimum to longer return windows](longer.md) · [Verification](../verification/README.md)
