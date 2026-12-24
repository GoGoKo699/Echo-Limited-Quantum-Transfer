# Longer deadlines in the first echo window

Continue from the [three-piece pulse and optimality inequality](residence.md#compute-the-pulse). The switch parameter $`D`$ below has the same meaning as on that page.

For every finite $`\log 2\lt d\le L`$, the same three pieces give the minimum at $`\kappa T=3L+2d`$. In this range start the search at a **positive** penalty $`\alpha_{\min}`$. Define

```math
\Phi_\alpha(w)=\int_0^d Q(t)\,dt-w,\qquad
\Phi_{\alpha_{\min}}(1/2)=0 .
```

The second equation has a unique solution in $`(0,4de^d]`$. For each $`\alpha\ge\alpha_{\min}`$ solve $`\Phi_\alpha(w)=0`$ in $`0\lt w\le1/2`$, then compute $`R_\alpha=b(d)^2`$ and $`J_\alpha=\int_0^d h^2`$ as above. Choose any such $`\alpha`$ satisfying

```math
R_\alpha=R_*=\frac{e^{d-L}}{2-e^{d-L}} .
```

This choice always exists, including at $`d=L`$. The minimum return energy and integrated line population are

```math
H_{\min}=\frac{2J_\alpha}{1+R_*+2J_\alpha},
\qquad
\mathcal A_{\mathrm{ch},\min}=t_0(1+2H_{\min}).
```

### The lower end of the penalty range

First compute only $`\ell,c,x,Q`$ from the switching tests, without evolving $`b`$ on III. Put $`D=2+\alpha w+c`$ and $`E=e^{d-c}`$. Use these definitions even if $`c=d`$, when the integral on III is zero. For all $`\alpha\ge0`$ and $`0\le w\le1/2`$, the tests are well defined. On I we have $`x'=x+Q\le1`$ until the first switch. On II, $`x'=1`$ and the product $`(1-x)(2+\alpha w+t)`$ starts at least at one and decreases strictly. Thus $`x\lt1`$ up to $`c`$, and $`Q`$ is positive throughout. The switches and the integral of $`Q`$ vary continuously, including at clipped endpoints. At $`\alpha=0`$ piece I is absent.

Fix $`w=1/2`$. Since $`x'\ge x`$ before $`c`$, we have $`x(c)\ge e^c/2`$, so $`c\lt\log 2\lt d`$. In particular III is always present in this test. At zero penalty $`c=0`$ and $`\Phi_0(1/2)=(e^d-2)/2\gt0`$. At positive penalty $`Q\le2e^d/\alpha`$ on all three pieces. For II this follows from its decreasing $`Q`$ and the value at the first switch, or from $`\ell=0`$, which requires $`\alpha\le4`$. For III use $`D\ge\alpha/2`$. Hence $`\Phi_\alpha(1/2)\le0`$ for $`\alpha\ge4de^d`$.

To prove strict decrease in $`\alpha\gt0`$, set

```math
U=\int_0^\ell\frac{1+e^t}{\alpha^2}\,dt,\qquad
V=\int_0^\ell e^{\ell-t}\frac{1+e^t}{\alpha^2}\,dt\le e^\ell U .
```

At fixed $`t`$ on II the derivative $`\partial_\alpha x(t)=-V`$. Indeed, differentiate $`x'=x+Q`$ on I. The shift of $`\ell`$ cancels because $`x'=1`$ on both sides at the switch. If I is absent then $`U=V=0`$. Differentiating $`(1-x(c))D=1`$ gives $`\partial_\alpha c=(w+D^2 V)/(D^2-1)`$. Using continuity of $`Q`$ at both switches,

```math
\partial_\alpha\Phi_\alpha(1/2)
=-U+(c-\ell)V-\frac{E-1}{D}\frac{w+DV}{D-1}\lt0 .
```

Here $`(c-\ell)e^\ell\le c\lt\log 2\lt1`$ since $`(c-\ell)e^\ell`$ decreases with $`\ell`$ for fixed $`c\lt1`$, and $`E\gt1`$. The one-sided formulas agree as I disappears. This proves the claimed bracket and uniqueness of $`\alpha_{\min}`$.

### The join equation and the receiver cap

For any $`\alpha\ge\alpha_{\min}`$, the signs $`\Phi_\alpha(0)\gt0`$ and $`\Phi_\alpha(1/2)\le0`$ give a root. **At every root** with III present,

```math
\frac{E-1}{D}=\int_c^d Q(t)\,dt\le w\le\frac12 .
```

Since $`D=2+\alpha w+c\gt2`$, this implies $`E\lt D`$. Consequently $`h/a=Q\lt1`$ on III, even for large $`d`$. The expression for $`b^2`$ there is positive and nondecreasing. At the switch $`a-h=b`$, and subsequently $`a-h`$ decreases and stays positive. Thus the late receiver meets its rate cap. The other cap checks above use only the switching tests and $`-h/2\le h'`$ on I, $`h'\le h/2`$ on all pieces. They apply unchanged. We have $`b\gt0`$, $`h\gt0`$, and $`v\gt0`$ for $`t\lt d`$, with $`v`$ vanishing linearly at $`d`$.

To check uniqueness use the derivative from the join calculation,

```math
\partial_w\Phi_\alpha(w)=-1-(c-\ell)e^\ell
+ (E-1)\frac{e^\ell-\alpha/D}{D-1}.
```

At a root with $`c=d`$ the last term vanishes. With III present, $`(E-1)/(D-1)\lt1`$. If $`\ell=0`$, the last term is strictly below one. If $`0\lt\ell\lt d`$, the first switch gives $`e^\ell-\alpha/D=e^\ell(c-\ell)/D`$. In either case the derivative is strictly negative. These bounds apply one-sided at changes of pieces. Every zero is therefore isolated and crossed downwards, with the same left-hand sign at a possible endpoint zero. There can be only one. Continuity of the equation on the compact search interval now gives continuous dependence of the root, $`R_\alpha`$ and $`J_\alpha`$ on $`\alpha`$.

### Reaching the required ratio

At $`\alpha=\alpha_{\min}`$, we have $`w=1/2`$, and $`Q\le1-x\le1/2`$ up to $`c`$. Since $`x(c)=1-1/D\ge e^c/2`$, the join equation implies

```math
E\ge 1+\frac{D(1-c)}2
\ge 1+\frac{1-c}{2-e^c}\ge2 .
```

The last step uses $`e^c\ge1+c`$. Integrating on III gives

```math
R_{\alpha_{\min}}
=E-1+\frac{E}{D^2}\big[(D-1)^2-(E-1)\big]\gt1 ,
```

because $`2\le E\lt D`$. This ratio serves only to bracket the target. For sufficiently large $`\alpha`$, $`w=(d+e^d-1)/\alpha`$ keeps I active throughout, and $`R_\alpha\to0`$. Thus continuity reaches every $`0\lt R_*\le1`$.

For the selected positive penalty the comparison inequality for a competitor with $`Y\ge R_*`$ gives $`J/(1+Y)\ge J_\alpha/(1+R_*)`$. All its weights are defined by the positivity checks above and their signs follow from the switching tests. Restoring unit initial population proves the lower bound. With $`R_\alpha=R_*`$ the symmetric middle interval and the reversed final pulse attain it. When $`d=L`$ the middle interval has zero length and the endpoint populations already agree.
