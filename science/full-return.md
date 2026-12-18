# Restoration of the full active column

The [threshold theorem](threshold.md) gives a necessary condition for eliminating first-order spectator leakage and the second-order relative phase. To restore the whole active column, we must additionally eliminate any common return phase and unintended amplitude on the gate auxiliary. This chapter shows that the threshold remains the same when a shared second-order resonant area correction is available.

We use the Hamiltonian and inaccessible two-sector label of the [model](model.md). The detuning magnitude is strictly positive. All coefficients below refer to fixed duration and detuning as the weak-coupling parameter tends to zero.

## Full-column theorem

Let $`T>0`$, $`\delta>0`$ and $`s\in\{-1,+1\}`$. Allow a common resonant pulse of area

```math
\int_0^T g(t)\,dt=\pi+\varepsilon^2\eta,
```

where the real area correction $`\eta`$ is finite and independent of the inaccessible label. The auxiliary-to-leakage control $`u(t)`$ must be bounded independently of $`\varepsilon`$; there is no prescribed amplitude or bandwidth cap.

Then there exist common controls such that

```math
\max_{s=\pm1}\big\|U_s(T)|c\rangle+|c\rangle\big\|
=O(\varepsilon^3)
```

if and only if

```math
\delta T>\pi.
```

Necessity allows a variable leading resonant waveform and both quadratures of the auxiliary control. Sufficiency uses a constant resonant waveform, one imaginary auxiliary quadrature, and the real resonant area correction.

This statement concerns the full active column, not the complete three-level unitary. It implies a coherent logical isometry when all the other logical columns are defined to be unchanged by these controls, as in the ideal reduced CZ model. It does not assert that this assumption holds for every physical implementation.

## Second-order return amplitudes

Write $`g(t)=g_0(t)+\varepsilon^2g_2(t)`$, where the leading resonant angle is $`\theta(t)=\int_0^t g_0(r)\,dr`$, with $`\theta(T)=\pi`$, and $`\int_0^T g_2(t)\,dt=\eta`$. In the interaction picture of the leading Hamiltonian, the first-order leakage matrix elements from the active and auxiliary levels are respectively

```math
\begin{aligned}
f_s(t)&=e^{is\delta t}
\big(\cos\theta(t)-i u(t)\sin\theta(t)\big),\\
\beta_s(t)&=e^{is\delta t}
\big(-i\sin\theta(t)+u(t)\cos\theta(t)\big).
\end{aligned}
```

Define the integrated coupling and two return coefficients:

```math
\begin{aligned}
F_s(t)&=\int_0^t f_s(r)\,dr,\\
J_s&=\int_0^T f_s(t)^*F_s(t)\,dt,\\
B_s&=\int_0^T \beta_s(t)^*F_s(t)\,dt.
\end{aligned}
```

At the end of the unperturbed cyclic pulse, the leading unitary is minus the identity on the active and gate-auxiliary levels. Transforming the first two Dyson terms back to the physical frame gives

```math
\begin{aligned}
\langle c|U_s(T)|c\rangle
&=-1+\varepsilon^2J_s+O(\varepsilon^4),\\
\langle a|U_s(T)|c\rangle
&=\varepsilon^2(B_s+i\eta)+O(\varepsilon^4),\\
\langle l|U_s(T)|c\rangle
&=-i\varepsilon e^{-is\delta T}F_s(T)+O(\varepsilon^3).
\end{aligned}
```

In particular, the shared area correction contributes $`+i\varepsilon^2\eta`$ to the auxiliary amplitude: the interaction-picture order-two term is multiplied by the final minus identity. The correction has no order-two active return term. For fixed bounded waveforms, the Dyson series converges in norm. The sharper parity of the remainders follows because conjugation by the unitary that negates only the leakage level sends the Hamiltonian at $`\varepsilon`$ to that at $`-\varepsilon`$.

Thus full-column restoration requires both leakage coefficients $`F_s(T)`$ to vanish and both active return coefficients $`J_s`$ to vanish, not merely their difference. The relative-phase obstruction from [the threshold theorem](threshold.md) rules this out when $`\delta T\leq\pi`$. The shared area correction cannot evade that obstruction.

It remains to construct exact cancellations of all the required coefficients when $`\delta T>\pi`$.

## Reducing the sufficiency problem to two real integrals

Take the constant leading pulse $`g_0=\pi/T`$, so $`\theta(t)=\pi t/T`$, and a purely imaginary auxiliary control $`u(t)=i w(t)`$ with real $`w`$. Define a smooth real function $`y`$ satisfying the endpoint data

```math
\begin{aligned}
y(0)=y(T)&=y'(0)=y'(T)=0,\\
y''(0)&=\delta,\qquad y''(T)=-\delta.
\end{aligned}
```

From this function construct

```math
\begin{aligned}
h&=\frac{y''+\delta^2y}{\delta},\\
w&=\frac{h-\cos\theta}{\sin\theta},\\
j&=\frac{h\cos\theta-1}{\sin\theta}
=-\sin\theta+w\cos\theta.
\end{aligned}
```

The endpoint data ensure that both quotient numerators vanish at the endpoints. Since the denominator has simple zeros there, the controls and coefficients have smooth, bounded endpoint extensions.

By uniqueness of the solution of the forced oscillator equation with zero initial data,

```math
y(t)=\int_0^t \sin\big(\delta(t-r)\big)h(r)\,dr.
```

The other two endpoint conditions therefore imply $`F_s(T)=0`$ for both labels, where now $`f_s=e^{is\delta t}h`$. In addition,

```math
e^{-is\delta t}F_s(t)=\frac{y'(t)}{\delta}-is y(t),
\qquad
\beta_s(t)=i e^{is\delta t}j(t).
```

Introduce the two real functionals

```math
\begin{aligned}
S(y)&=\frac{\delta^2\|y\|_2^2-\|y'\|_2^2}{\delta},\\
I(y)&=\int_0^T j(t)y(t)\,dt.
\end{aligned}
```

The norm here is the usual time-domain $`L^2`$ norm. The return coefficients are particularly simple:

```math
\begin{aligned}
J_s&=\frac{1}{\delta}\int_0^T h(t)y'(t)\,dt-is S(y),\\
B_s&=-\frac{i}{\delta}\int_0^T j(t)y'(t)\,dt-s I(y).
\end{aligned}
```

We used integration by parts to identify $`\int_0^T h(t)y(t)\,dt=S(y)`$. The real part of $`J_s`$ is automatically zero, since it equals $`|F_s(T)|^2/2`$.

Consequently, finding an admissible $`y`$ with $`S(y)=I(y)=0`$ removes both common and relative active return phase. Its auxiliary coefficient is a common purely imaginary number

```math
B_s=iA,\qquad
A=-\frac{1}{\delta}\int_0^T j(t)y'(t)\,dt.
```

A shared area correction $`\eta=-A`$ then eliminates that coefficient as well.

## Constructing the function near the threshold

Suppose $`\pi\lt \delta T\leq 2\pi`$. It is not enough in this regime to seek an antisymmetric function alone. An antisymmetric function has Dirichlet Rayleigh quotient at least $`(2\pi/T)^2`$, which would force a strictly negative $`S`$ under the clamped endpoint conditions.

Instead use both reflection parities about $`T/2`$. We call a real function odd or even according to whether it is antisymmetric or symmetric under $`t\mapsto T-t`$. The first Dirichlet mode is even and has Rayleigh quotient $`(\pi/T)^2`$. Smooth, even, compactly supported approximants to that mode in the Dirichlet Sobolev norm therefore provide a nonzero function $`q`$ with $`S(q)>0`$.

Choose an odd initial function satisfying all required endpoint derivatives, for example

```math
y_0(t)=\frac{\delta}{2T^3}t^2(T-t)^2(T-2t).
```

Adding any smooth, odd, compactly supported function preserves the endpoint data. Every resulting $`y_0`$ satisfies $`S(y_0)\lt 0`$. At the endpoint $`\delta T=2\pi`$, equality would require a multiple of the second Dirichlet sine mode, which fails the derivative endpoint conditions.

For $`y=y_0+\alpha q`$, parity separates the two conditions. First,

```math
S(y)=S(y_0)+\alpha^2 S(q).
```

Second, using that $`\cot\theta`$ is odd and $`\csc\theta`$ is even, expansion of $`I(y)`$ gives

```math
\begin{aligned}
I(y)&=\alpha\left[L(y_0,q)
-\int_0^T q(t)\csc\theta(t)\,dt\right],\\
L(p,q)&=\frac{1}{\delta}\int_0^T\cot\theta
\left[q(p''+\delta^2p)+p(q''+\delta^2q)\right]dt.
\end{aligned}
```

The pure parity terms integrate to zero; only the mixed quadratic term and the even linear term survive. Thus an odd modification of $`y_0`$ can be used to solve one linear equation, independently of the required positive value of $`\alpha^2`$.

To prove that the needed modification exists, integrate by parts for compactly supported $`p`$:

```math
\begin{aligned}
L(p,q)&=\frac{1}{\delta}\int_0^T p(t)M(q)(t)\,dt,\\
M(q)&=(q\cot\theta)''+q''\cot\theta
+2\delta^2q\cot\theta.
\end{aligned}
```

The function $`M(q)`$ is smooth, odd, and compactly supported. It cannot vanish identically. If it did, $`q`$ would solve a regular homogeneous linear second-order ODE on the open interval $`(0,T/2)`$, whose leading coefficient $`2\cot\theta`$ is nonzero there. Since $`q`$ is zero near the initial endpoint, uniqueness would force it to vanish throughout that half interval, and symmetry would force it to vanish everywhere. This contradicts $`S(q)>0`$.

It follows that

```math
L(M(q),q)=\frac{1}{\delta}\|M(q)\|_2^2>0.
```

Modify $`y_0`$ by a real multiple of $`M(q)`$ to make $`L(y_0,q)=\int_0^T q\csc\theta\,dt`$. This preserves its endpoint conditions and its strictly negative $`S(y_0)`$. Finally set

```math
\alpha=\sqrt{-S(y_0)/S(q)}.
```

Then both $`S(y)=0`$ and $`I(y)=0`$ hold exactly.

## Constructing the function above the second mode

Suppose instead $`\delta T>2\pi`$. In this regime an odd function alone suffices.

The second Dirichlet mode is odd and has Rayleigh quotient $`(2\pi/T)^2`$. By approximating it with smooth odd compactly supported functions, one obtains a function $`q_+`$ with $`S(q_+)>0`$. Using an odd Dirichlet sine mode of sufficiently high frequency and the same approximation argument gives $`q_-`$ with $`S(q_-)\lt 0`$.

Start with the same odd polynomial $`y_0`$. Add sufficiently large finite multiples of $`q_+`$ and $`q_-`$ to obtain two odd admissible functions with opposite signs of $`S`$. Interpolate linearly between them. The endpoint conditions and odd parity are preserved, and continuity ensures a zero of $`S`$ along the interpolation.

For odd $`y`$, the function $`h`$ is odd while $`j`$ is even, so $`I(y)=0`$ automatically. This completes the construction in the remaining regime.

## Final waveform and interpretation

For either regime, use the constructed $`y`$ to recover $`w`$ and $`A`$, then implement

```math
u(t)=i w(t),
\qquad
g(t)=\frac{\pi}{T}-\frac{\varepsilon^2 A}{T}.
```

All three amplitudes now have their required leading coefficients:

```math
\begin{aligned}
\langle c|U_s(T)|c\rangle&=-1+O(\varepsilon^4),\\
\langle a|U_s(T)|c\rangle&=O(\varepsilon^4),\\
\langle l|U_s(T)|c\rangle&=O(\varepsilon^3).
\end{aligned}
```

These estimates hold for both labels under the same waveform and the same area correction. The achieved norm error is $`O(\varepsilon^3)`$ on the active column. If all other computational columns are untouched, the coherent isometry error on the full logical input subspace has the same order; the orthogonal label sectors make this a worst-case bound, including input superpositions and entanglement with a reference.

The theorem is asymptotic in weak coupling, at fixed detuning and duration. Its existence construction does not supply a uniform auxiliary-amplitude bound as the duration approaches the threshold, nor does it guarantee a prescribed bandwidth, suppression of unrelated leakage channels, or exact restoration at finite coupling. Those are different control constraints.

The [peak-control cost theorem](control-cost.md) establishes a stronger divergence for this full-column task than for leakage and relative-phase cancellation alone. At fixed constant leading pulse, its minimum auxiliary peak amplitude has order $`(\delta T-\pi)^{-2}`$ near the threshold.
