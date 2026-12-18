# Peak-control cost near the threshold

The [full-column theorem](full-return.md) is an existence result, not a fixed-hardware time guarantee. Correcting only spectator leakage and the relative return phase costs less, in order, than restoring the full active column.

## Normalization and result

Rescale time to $`t\in[0,1]`$, and write

```math
D=\delta T,\qquad \Delta=D^2-\pi^2,\qquad \lambda=\varepsilon T.
```

The small-coupling expansion is in $`\lambda`$ at fixed $`D`$. For the matching cost theorem we fix the leading resonant pulse to $`g_0=\pi`$ in dimensionless time (equivalently $`g_0=\pi/T`$ in physical time). The physical auxiliary-to-leakage coupling is $`\varepsilon u`$. We allow bounded complex waveforms and, for full-column restoration, a common second-order resonant area trim. No bandwidth or derivative cap is imposed.

**Peak-cost theorem.** As $`D\downarrow\pi`$ from above, the infimum of $`1+\|u\|_\infty`$ over controls achieving the stated exact Taylor-coefficient cancellations has the following orders:

| Objective | Necessary peak order (both quadratures allowed) | Sufficient peak order (imaginary quadrature) |
| --- | ---: | ---: |
| First-order spectator leakage and second-order relative active return phase | $`\Omega((D-\pi)^{-1})`$ | $`O((D-\pi)^{-1})`$ |
| Full active column through second order, with common area trim | $`\Omega((D-\pi)^{-2})`$ | $`O((D-\pi)^{-2})`$ |

The constants are independent of sufficiently small positive $`D-\pi`$; numerical prefactors are not optimized. Since $`\Delta=(D-\pi)(D+\pi)`$, powers of these two small gaps are equivalent. The stronger exponent for full restoration arises from the differential auxiliary amplitude.

## Common notation and spectral estimate

Let $`\theta=\pi t`$ and define the complex forcing and oscillator,

```math
q(t)=\cos\theta-iu(t)\sin\theta=h(t)-ik(t),
\qquad y''+D^2y=Dq .
```

Here $`h,k`$ are real, and the solution has zero initial position and velocity. This combines the two real oscillator responses of the [threshold theorem](threshold.md). First-order spectator closure for both signs implies

```math
y(0)=y'(0)=y(1)=y'(1)=0.
```

Vanishing second-order relative phase is then equivalent to

```math
\|y'\|_2^2=D^2\|y\|_2^2.
```

All integrals and norms in this chapter are on the dimensionless interval. Decompose

```math
e_1(t)=\sqrt{2}\sin(\pi t),\quad
y=a e_1+z,\quad
\int_0^1 e_1z\,dt=0,\quad R=|a|.
```

The second Dirichlet eigenvalue is separated from $`D^2`$ for small positive $`\Delta`$. Parseval's identity gives

```math
\begin{aligned}
\|z'\|_2^2-D^2\|z\|_2^2&=\Delta R^2,\\
\|z'\|_2^2&\le C\Delta R^2,\\
\|y\|_2&\le C R.
\end{aligned}
```

Indeed, $`\|z\|_2^2\le\|z'\|_2^2/(4\pi^2)`$. Positive constants denoted by $`C`$ or $`c`$ may change between inequalities but are independent of the waveform and sufficiently small $`\Delta`$. The number $`R`$ is nonzero: otherwise these relations force $`y=q=0`$, whereas the bounded control makes $`h`$ positive near the initial endpoint.

## Lower bound for leakage and relative phase

Set $`b=1+\|u\|_\infty`$. Since $`|\sin\theta|\le\pi t`$, the forcing satisfies $`|q(t)|\le C(1+bt)`$ near the initial endpoint. The oscillator integral formula then gives

```math
|y'(t)|\le C(t+bt^2).
```

The first sine mode has derivative bounded away from zero near that endpoint. Choose a sufficiently small fixed constant $`c_1>0`$ and put

```math
\rho=c_1\min\{1,R,\sqrt{R/b}\}.
```

On $`0\le t\le\rho`$, the magnitude bound on $`y'`$ is less than half a fixed lower bound on $`|a e_1'|`$. Thus $`|z'(t)|\ge cR`$ there. The spectral estimate implies

```math
cR^2\rho\le\|z'\|_2^2\le C\Delta R^2 .
```

For sufficiently small $`\Delta`$, the constant alternative in the minimum cannot apply. Consequently at least one of the following inequalities holds:

```math
R\le C\Delta\qquad\text{or}\qquad R\le Cb\Delta^2.
```

**Equation (1).**

Suppose now that $`b\Delta`$ is less than a sufficiently small fixed constant. Either alternative in (1) implies $`R\le C\Delta`$, so $`bR`$ is also small. For $`0\le t\le c_2/b`$, with fixed sufficiently small $`c_2>0`$, we have $`h(t)\ge1/2`$ and the oscillator cosine kernel is at least $`1/2`$. Thus

```math
y_h'(t)=D\int_0^t\cos(D(t-v))h(v)\,dv
\ge Dt/4.
```

On $`[c_2/(2b),c_2/b]`$ this derivative is at least $`c/b`$. The first-mode derivative has magnitude at most $`CR`$, less than half that bound when $`bR`$ is small. Therefore $`\|z'\|_2^2\ge c b^{-3}`$, incompatible with $`\|z'\|_2^2\le C\Delta R^2\le C'\Delta^3`$ unless $`b\Delta\ge c`$. Taking the small-constant hypothesis below this bound proves

```math
1+\|u\|_\infty\ge c/\Delta .
```

This permits either quadrature and any common second-order resonant area trim, which does not alter the leakage or relative-phase coefficients.

## Additional condition for full-column restoration

Equality of the two second-order auxiliary return amplitudes is necessary if a common area trim is to eliminate them. Use the coefficients $`B_s`$ of [full return](full-return.md), now on the dimensionless interval. Direct substitution gives

```math
\begin{aligned}
f_s(t)&=e^{isDt}q(t),\\
\beta_s(t)&=ie^{isDt}\big(q(t)\cot\theta-\csc\theta\big),\\
e^{-isDt}F_s(t)&=y'(t)/D-is y(t),\\
B_+-B_-&=-2\int_0^1(\overline q\cot\theta-\csc\theta)y\,dt.
\end{aligned}
```

Hence a necessary condition for full restoration, for arbitrary complex $`u`$, is

```math
\int_0^1\csc\theta\,y\,dt
=\frac1D\int_0^1\cot\theta\,(\overline{y''}+D^2\overline y)y\,dt .
```

**Equation (2).**

A shared area trim changes both auxiliary amplitudes equally, so cannot affect (2). Let $`r=y/\sin\theta`$. The clamped data and bounded forcing imply that $`r`$ extends continuously, with zero endpoint values. Integration by parts with the first Dirichlet mode gives

```math
E:=\int_0^1\sin^2\theta\,|r'|^2\,dt
=\|y'\|_2^2-\pi^2\|y\|_2^2
=\Delta\|y\|_2^2\le C\Delta R^2.
```

**Equation (3).**

The left side of (2) equals $`\int r`$ and satisfies

```math
\left|\int_0^1r\,dt\right|
\ge\sqrt{2}R-\int_0^1\frac{|z|}{\sin\theta}\,dt
\ge\sqrt{2}R-C\|z'\|_2\ge cR.
```

**Equation (4).**

For the middle inequality, use $`|z(t)|\le\sqrt{\min(t,1-t)}\|z'\|_2`$ from Cauchy-Schwarz and the zero endpoint values. The resulting reciprocal-sine weighted bound is integrable.

The right-hand integral of (2), before its factor $`1/D`$, simplifies to

```math
\begin{aligned}
Q={}&-\int_0^1\sin\theta\cos\theta\,|r'|^2\,dt\\
&+\pi\int_0^1\overline{r'}r\,dt
+\Delta\int_0^1\sin\theta\cos\theta\,|r|^2\,dt.
\end{aligned}
```

**Equation (5).**

Indeed, substitute $`y=\sin\theta\,r`$, expand its second derivative, then integrate the term $`\sin\theta\cos\theta\,\overline{r''}r`$ by parts. The derivative coefficient is $`2\pi\cos^2\theta-(\sin\theta\cos\theta)'=\pi`$. One may first integrate away from the endpoints; the bounds below show that the boundary terms vanish. The middle integral is purely imaginary.

## Lower bound for full-column restoration

Write $`d(t)=\min(t,1-t)`$. The oscillator formula and its version run backward from the zero terminal data give

```math
|y(t)|\le C(d(t)^2+bd(t)^3),\quad
|y'(t)|\le C(d(t)+bd(t)^2).
```

Division by the sine and differentiation then give

```math
|r(t)|\le C(d(t)+bd(t)^2),\quad
|r'(t)|\le C(1+bd(t)).
```

**Equation (6).**

Fix $`0\lt \sigma\lt 1/4`$ and $`m=\sigma+b\sigma^2`$. Split the terms in (5) into endpoint intervals of length $`\sigma`$ and their complement.

For the first and third terms, (6) bounds the endpoint contributions by $`Cm^2`$. In the interior, the ratio $`|\sin\theta\cos\theta|/\sin^2\theta`$ is at most $`C/\sigma`$, so (3) and the bound on $`\|y\|_2`$ bound their contributions by $`C\Delta R^2/\sigma`$.

In the middle term, subtract $`r(1/2)`$ from its second factor, using $`\int r'=0`$. We have $`|r(1/2)|\le CR`$ by the first-mode estimate. Weighted Cauchy-Schwarz using (3) also gives

```math
|r(t)-r(1/2)|
\le\sqrt E
\left|\int_{1/2}^t\frac{dv}{\sin^2(\pi v)}\right|^{1/2}
\le\frac{C\sqrt{\Delta}R}{\sqrt{d(t)}}.
```

On the endpoints (6) bounds the middle integral after subtraction by $`C(m^2+Rm)`$. In the interior,

```math
\begin{aligned}
\int_\sigma^{1-\sigma}|r'||r-r(1/2)|\,dt
&\le\sqrt E\left(\int_\sigma^{1-\sigma}
\frac{|r-r(1/2)|^2}{\sin^2\theta}\,dt\right)^{1/2}\\
&\le C\Delta R^2/\sigma .
\end{aligned}
```

The last step uses $`\int_\sigma^{1-\sigma}d(t)^{-3}\,dt\le C/\sigma^2`$. Combining (2), (4), and (5) now gives

```math
cR\le C\left(m^2+Rm+\Delta R^2/\sigma\right),
\qquad m=\sigma+b\sigma^2.
```

**Equation (7).**

Suppose $`b\Delta^2`$ is less than a sufficiently small positive constant. Equation (1) gives $`R\le C(\Delta+b\Delta^2)`$, so $`R`$ is also small. Choose $`\sigma=K\Delta R`$, with fixed $`K`$ large enough that the final term on the right of (7) is at most $`cR/4`$ including its constant. For small $`\Delta`$ this cutoff is admissible, and

```math
m=R\big(K\Delta+K^2 b\Delta^2 R\big).
```

The parenthesized factor can be made arbitrarily small by reducing the two assumed small constants after fixing $`K`$. Thus the other terms in (7), divided by $`R`$, are arbitrarily small. This contradicts (7) and proves

```math
1+\|u\|_\infty\ge c/\Delta^2 .
```

This is necessary even with both quadratures and any shared second-order area trim, as it uses the relative auxiliary condition rather than asserting any correction of common errors.

## Matching upper bounds

We construct imaginary-quadrature controls attaining both orders. Write

```math
S(y)=\frac{D^2\|y\|_2^2-\|y'\|_2^2}{D}.
```

Choose a fixed smooth cutoff $`\chi(x)`$ that is zero for $`x\le1/2`$ and one for $`x\ge1`$, and put $`\psi=1-\chi`$. For small positive $`\Delta`$, set $`\ell=c_0\Delta`$ with a sufficiently small fixed positive $`c_0`$. Use the symmetric first-mode cutoff and antisymmetric endpoint function

```math
\begin{aligned}
q_\ell(t)&=\sin(\pi t)\chi(t/\ell)\chi((1-t)/\ell),\\
y_0(t)&=\frac D2\left[
t^2\psi(t/\ell)-(1-t)^2\psi((1-t)/\ell)\right].
\end{aligned}
```

The former vanishes in neighborhoods of the endpoints; the latter is clamped with prescribed second derivatives $`y_0''(0)=D`$ and $`y_0''(1)=-D`$. We have

```math
S(q_\ell)\ge c\Delta,\qquad
0<-S(y_0)\le C\ell^3.
```

**Equation (8).**

For the first estimate, the difference between $`q_\ell`$ and the first sine is confined to the endpoint layers, has magnitude $`O(\ell)`$, and derivative bounded by a constant. Its Dirichlet energy defect above $`\pi^2`$ is $`O(\ell)`$: the cross term with the sine cancels by integration by parts. Meanwhile $`\|q_\ell\|_2^2`$ stays bounded away from zero. A sufficiently small choice of $`c_0`$ proves the result. For the second estimate, use reflection antisymmetry and the second Dirichlet eigenvalue, and note that $`y_0=O(\ell^2)`$ and $`y_0'=O(\ell)`$ on support of length $`2\ell`$.

### Leakage and relative phase

Set $`y=y_0+\alpha q_\ell`$ with

```math
\alpha=\sqrt{-S(y_0)/S(q_\ell)}=O(\ell).
```

Reflection parity removes the cross term, so $`S(y)=0`$, and the endpoint data give first-order closure at both signs. Recover the imaginary waveform by

```math
h=\frac{y''+D^2y}{D},\qquad
u=i\frac{h-\cos\theta}{\sin\theta}.
```

On the endpoint layers, the derivative of $`h`$ is $`O(\ell^{-1})`$: both $`y_0'''`$ and $`\alpha q_\ell'''`$ are of that order. Because the numerator vanishes at the endpoints, division by the simple sine zero bounds $`|u|`$ by $`O(\ell^{-1})`$ throughout these layers. In the interior, $`h=\alpha\Delta\sin\theta/D`$, and $`|\cot\theta|=O(\ell^{-1})`$. This attains the first peak order.

### Full active column

To impose the additional auxiliary condition in the full-return chapter, define

```math
Q_0(x)=x\chi(x),\qquad
P(x)=(Q_0(x)/x)''+Q_0''(x)/x
=2\chi''(x)+2\chi'(x)/x,
```

with the quotient extended smoothly by zero near zero. The smooth function $`P`$ is supported in the cutoff transition and is nonzero. Otherwise $`(x\chi')'=0`$ there, and its flat boundary portions would force the cutoff to be constant. The antisymmetric interior modification

```math
p_\ell(t)=\ell\big[P(t/\ell)-P((1-t)/\ell)\big]
```

retains the prescribed endpoint data. For the bilinear form of [full return](full-return.md),

```math
L(p,q)=\frac1D\int_0^1\cot\theta
\left[q(p''+D^2p)+p(q''+D^2q)\right]dt,
```

we have

```math
\begin{aligned}
L(p_\ell,q_\ell)&\longrightarrow
\frac{2}{\pi}\int_{1/2}^{1}P(x)^2\,dx>0,\\
L(y_0,q_\ell)&=O(\ell),\\
\int_0^1 q_\ell\csc\theta\,dt&\longrightarrow1.
\end{aligned}
```

**Equation (9).**

For the first line, both endpoint contributions are equal by parity. Substitute $`t=\ell x`$ on the left endpoint layer. Then $`q_\ell\sim\pi\ell Q_0`$, $`p_\ell=\ell P`$, and $`\cot(\pi\ell x)\sim1/(\pi\ell x)`$. The corresponding derivative scalings give the limit

```math
\frac{2}{\pi}\int_{1/2}^1
\frac{Q_0P''+P Q_0''}{x}\,dx
=\frac{2}{\pi}\int_{1/2}^1P^2\,dx .
```

The equality follows by integration by parts and the definition of $`P`$. There is no endpoint singularity on this support. The second line of (9) follows because on the overlap $`q_\ell=O(\ell)`$, $`q_\ell''=O(1/\ell)`$, $`y_0=O(\ell^2)`$, $`y_0''=O(1)`$, and the cotangent is $`O(1/\ell)`$. The final line is the integral of the cutoff product.

Consequently the following coefficient is uniformly bounded for small $`\Delta`$:

```math
\beta=
\frac{\int_0^1 q_\ell\csc\theta\,dt-L(y_0,q_\ell)}
{L(p_\ell,q_\ell)}.
```

Replace $`y_0`$ with the modified odd part $`y_o=y_0+\beta p_\ell`$. Its quadratic form remains strictly negative by reflection antisymmetry, and $`-S(y_o)=O(\ell)`$ because its derivative is now of order one on the endpoint layers. Set

```math
\alpha=\sqrt{-S(y_o)/S(q_\ell)}=O(1),
\qquad y=y_o+\alpha q_\ell.
```

Parity and the definition of $`\beta`$ guarantee $`S(y)=0`$ and $`I(y)=0`$, with the same $`I`$ as in the [full-column theorem](full-return.md). Thus the relative auxiliary amplitude vanishes as well. Recover $`u`$ and add the common second-order resonant area trim as in that construction.

Now the third derivatives of endpoint contributions are $`O(\ell^{-2})`$, so the derivative of $`h`$ is $`O(\ell^{-2})`$. Its matching endpoint values again bound the quotient by $`O(\ell^{-2})`$ in the endpoint layers. The interior cotangent bound is unchanged. Thus $`1+\|u\|_\infty=O(\Delta^{-2})`$, matching the full-column lower bound.

The chosen dimensionless trim coefficient $`\eta`$, defined by the area $`\pi+\lambda^2\eta`$, is at most $`O(\ell^{-1})`$. In physical units the corresponding coefficient multiplying $`\varepsilon^2`$ is $`T^2\eta`$. The dimensionless coefficient equals the integral of $`j y'/D`$, with $`j=(h\cos\theta-1)/\sin\theta`$. On the endpoint layers the numerator of $`j`$ vanishes at the endpoint and its derivative is $`O(\ell^{-2})`$, so $`j=O(\ell^{-2})`$ and $`y'=O(1)`$ on a set of length $`2\ell`$. In the interior $`j=O(1+|\csc\theta|)`$ and $`y'=O(1)`$, giving at most a logarithmic integral. The edge contribution dominates. No optimality for the separate trim cost is asserted.


## A fixed peak cap has a positive threshold gap

This qualitative result need not assume a constant leading pulse. Permit a variable real leading angle $`\theta(t)=\int_0^t g_0(v)\,dv`$ with $`\theta(1)=\pi`$, a fixed bound $`|g_0|\le G`$, and a fixed auxiliary cap $`\|u\|_\infty\le B`$.

For these capped controls there is a strictly positive gap above $`D=\pi`$ for exact first-order closure plus second-order relative-phase cancellation. Otherwise select a sequence of such controls whose $`D`$ decreases to $`\pi`$. Their forcings are uniformly bounded. The corresponding oscillator solutions have uniformly bounded second derivatives, so a subsequence converges in $`C^1`$ on the interval. The clamped endpoint conditions and equality $`\|y'\|_2^2=D^2\|y\|_2^2`$ pass to the limit.

The limiting function cannot be identically zero: by the common bounds $`B,G`$, the real forcing is at least $`1/2`$ on one fixed initial interval and the oscillator derivative is bounded below by $`ct`$ there, uniformly along the sequence. Hence the limit is a nonzero clamped function with Dirichlet Rayleigh quotient $`\pi^2`$. This is impossible, since the first Dirichlet sine mode fails the derivative endpoint conditions. This argument does not provide the optimal capped threshold for a variable leading pulse.

For a constant leading pulse, the matching orders imply more: the detuning-time margin above $`\pi`$ is of order $`B^{-1}`$ for the leakage/phase objective and $`B^{-1/2}`$ for full-column restoration. These are statements about the least possible margin as the allowed peak grows, with the permitted common trim and no additional bandwidth constraint.

## A finite subcritical phase estimate

If $`0\lt D\lt \pi`$, impose the same bounds $`B,G`$ and assume the two first-order spectator amplitudes have been cancelled exactly. Set

```math
\tau=\min\left\{\frac14,\frac{1}{4G(B+1)},\frac{\pi}{3D}\right\}.
```

Since $`|\theta(t)|\le Gt`$, the real forcing is at least $`1/2`$ on this interval. Its oscillator derivative is at least $`Dt/4`$. The Dirichlet inequality now gives an explicit lower bound on the magnitude of the relative phase coefficient of $`\lambda^2`$,

```math
2|S(y_h)+S(y_k)|
\ge \frac{D\tau^3}{24}\left(1-\frac{D^2}{\pi^2}\right).
```

Indeed, $`\|y_h'\|_2^2\ge D^2\tau^3/48`$ by integrating the squared derivative bound, and the inequality $`-S(y_h)-S(y_k)\ge (1-D^2/\pi^2)\|y_h'\|_2^2/D`$ follows from the first Dirichlet eigenvalue.

This estimate is conditional on exact first-order closure, not a bound on an optimized combination of leakage and phase. At the threshold the estimate vanishes; the equality-case argument still proves a strictly nonzero phase coefficient for each bounded waveform.

## Scope

The matching exponents fix the leading constant resonant excursion. The compactness gap and finite subcritical estimate permit variable real fixed-axis leading waveforms under a uniform bound. None of these statements controls more general detuning terms, direct leakage-coupling modulation, conditional control, or access to the hidden label. Peak bounds do not, by themselves, constrain bandwidth or pulse energy.

Finally, the limits are ordered. For each fixed supercritical $`D`$, the waveforms and correction coefficient are finite and independent of $`\lambda`$, after which one takes the weak-coupling limit. As $`D`$ approaches the threshold, the necessary auxiliary amplitude diverges and the constants in the higher-order error estimates need not remain bounded. These theorems do not directly guarantee a finite-coupling hardware operating point arbitrarily close to $`D=\pi`$.

