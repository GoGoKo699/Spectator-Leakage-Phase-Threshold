# Exact threshold for leakage and relative-phase cancellation

Under the [model](model.md), first-order spectator leakage can be canceled in both signed-detuning sectors by one bounded complex waveform. That is not sufficient to prevent a second-order conditional phase.

## Theorem

Fix positive $`\delta`$ and $`T`$. With a common bounded complex auxiliary control and a leading real resonant pulse of area $`\pi`$, simultaneous cancellation of first-order leakage in both sectors and their second-order relative active return phase is possible if and only if

```math
\boxed{\delta T>\pi.}
```

Necessity allows every integrable leading resonant waveform of the stated fixed axis and every bounded complex auxiliary waveform. Sufficiency uses a constant leading resonant pulse and a smooth imaginary auxiliary waveform. The amplitude of this waveform is finite for each fixed detuning-duration pair above the boundary; a prescribed common amplitude or bandwidth cap is not asserted. At $`\delta T=\pi`$ the impossibility is strict. The theorem excludes the degenerate case $`\delta=0`$, in which the sectors coincide.

## First- and second-order coefficients

The interaction picture of $`g_0(t)X_{ca}+s\delta P_l`$ has the leakage matrix element

```math
f_s(t)=e^{is\delta t}
\big[\cos\theta(t)-i u(t)\sin\theta(t)\big].
```

Let

```math
F_s(t)=\int_0^t f_s(r)\,dr,\qquad
J_s=\int_0^T f_s(t)^*F_s(t)\,dt.
```

The physical leakage and active return amplitudes are

```math
\begin{aligned}
\langle l|U_s(T)|c\rangle
&=-i\varepsilon e^{-is\delta T}F_s(T)+O(\varepsilon^3),\\
\langle c|U_s(T)|c\rangle
&=-1+\varepsilon^2J_s+O(\varepsilon^4).
\end{aligned}
```

These are the first and second Dyson terms. The remainders follow from the norm-convergent finite-time expansion and the fact that a transition between the leakage level and either gate level changes the parity of the number of leakage interactions. A shared resonant area correction of order $`\varepsilon^2`$ contributes no active return term at order two; its auxiliary contribution is treated in [full return](full-return.md).

The order-two leakage-population coefficient in sector $`s`$ is exactly $`|F_s(T)|^2`$, while the relative return phase between the two sectors, after factoring out the intended sign, has coefficient $`-\mathrm{Im}(J_+-J_-)`$. The task imposes $`F_+(T)=F_-(T)=0`$ and vanishing of this relative-phase coefficient.

Write $`u=v+iw`$ with real $`v,w`$ and set

```math
h=\cos\theta+w\sin\theta,
\qquad k=v\sin\theta.
```

Then $`f_s=e^{is\delta t}(h-ik)`$. The two closure conditions imply separate Fourier orthogonality of the two real waveforms:

```math
\int_0^T e^{i\delta t}h(t)\,dt
=\int_0^T e^{i\delta t}k(t)\,dt=0.
```

Indeed, if the two Fourier integrals are denoted by $`H,K`$, closure gives $`H-iK=H^*-iK^*=0`$, and conjugating the second equality yields $`H+iK=0`$. Orthogonality at negative detuning then follows from reality.

## The quadratic phase identity

For either real function $`q=h,k`$, introduce

```math
y_q(t)=\int_0^t\sin\big(\delta(t-r)\big)q(r)\,dr,
\qquad
S_q=\int_0^T q(t)y_q(t)\,dt.
```

This defines a solution of

```math
y_q''+\delta^2y_q=\delta q,
\qquad y_q(0)=y_q'(0)=0.
```

Fourier orthogonality of $`q`$ makes both $`y_q(T)`$ and $`y_q'(T)`$ vanish. Integrating the differential equation against $`y_q`$ and using the endpoint conditions yields

```math
S_q=\frac{\delta^2\|y_q\|_2^2-\|y_q'\|_2^2}{\delta}.
```

The norm is the time-domain $`L^2`$ norm.

The coefficient of the relative phase admits an exact expression in these quadratic forms. Expanding the integrand of the difference of the two return coefficients gives

```math
\begin{aligned}
J_+-J_-={}&-2i\int_0^T dt\int_0^t dr\,
\sin\big(\delta(t-r)\big)\\
&\quad\times [h(t)+ik(t)][h(r)-ik(r)].
\end{aligned}
```

Taking imaginary parts removes the mixed terms and produces the identity

```math
\mathrm{Im}(J_+-J_-)=-2(S_h+S_k).
```

Hence, under the two leakage-closure conditions, the physical relative phase is

```math
\Delta\varphi
=2\varepsilon^2(S_h+S_k)+O(\varepsilon^4).
```

The imaginary quadrature may change the real source $`h`$ and the real quadrature contributes a second real source $`k`$. Their contributions to the relative phase have the same quadratic-form sign structure.

## Why the boundary is strict

The Dirichlet Poincare inequality on $`[0,T]`$ implies

```math
\|y_q'\|_2^2\geq\left(\frac{\pi}{T}\right)^2\|y_q\|_2^2.
```

If $`\delta T\lt \pi`$, every nonzero $`y_q`$ has strictly negative $`S_q`$. At $`\delta T=\pi`$, equality requires a first Dirichlet sine mode proportional to $`\sin(\pi t/T)`$. But that mode has nonzero endpoint derivative unless its coefficient is zero. The leakage-closure conditions require both derivatives to vanish. Thus every nonzero $`y_q`$ has strictly negative $`S_q`$ also at equality.

At least one such function must be nonzero. In fact the initial angle is zero, so continuity of $`\theta`$ and boundedness of $`w`$ give $`h(t)\geq1/2`$ on a sufficiently short initial interval. The differential equation would imply $`h=0`$ almost everywhere if $`y_h`$ were identically zero. This is impossible.

Therefore $`S_h\lt 0`$ and $`S_k\leq0`$ whenever $`\delta T\leq\pi`$ and first-order leakage is closed in both sectors. The exact phase identity rules out simultaneous relative-phase cancellation. A common resonant area correction cannot remove the relative phase. This is a fixed-interface obstruction, not a universal quantum speed limit independent of the available control operators.

## Smooth construction above the boundary

For $`\delta T>\pi`$, choose the constant leading pulse $`g_0=\pi/T`$ and a purely imaginary control $`u=iw`$. As in [full return](full-return.md), seek a smooth real function $`y`$ with endpoint values and derivatives

```math
\begin{aligned}
y(0)=y(T)&=y'(0)=y'(T)=0,\\
y''(0)&=\delta,\qquad y''(T)=-\delta.
\end{aligned}
```

Define

```math
h=\frac{y''+\delta^2 y}{\delta},\qquad
w=\frac{h-\cos(\pi t/T)}{\sin(\pi t/T)}.
```

The numerator vanishes at each endpoint, and the denominator has simple zeros there, so the quotient extends to a smooth bounded function on the closed interval. The clamped endpoint data ensure both leakage-closure conditions, by uniqueness of the forced oscillator solution. The phase condition reduces to

```math
Q(y)=\delta^2\|y\|_2^2-\|y'\|_2^2=0.
```

Start from any smooth function with the required endpoint data, for example the polynomial

```math
y_0(t)=\frac{\delta}{2T^3}t^2(T-t)^2(T-2t).
```

The first Dirichlet sine mode has positive $`Q`$ because $`\delta T>\pi`$. Approximation of this mode in the Dirichlet Sobolev norm by smooth compactly supported functions gives a compactly supported $`q_+`$ with $`Q(q_+)>0`$. A sufficiently high-frequency Dirichlet mode gives, by the same approximation, a smooth compactly supported $`q_-`$ with $`Q(q_-)\lt 0`$.

Adding compactly supported modifications preserves all required endpoint data. For sufficiently large finite real multiples $`R_+,R_-`$, the two candidates $`y_0+R_+q_+`$ and $`y_0+R_-q_-`$ have opposite values of $`Q`$. Interpolating between the candidates gives an admissible $`y`$ with $`Q(y)=0`$. The recovered control $`w`$ has the desired cancellations. This establishes the strict threshold.

Without the additional condition proved in [full return](full-return.md), this construction does not generally eliminate the second-order auxiliary amplitude. It establishes the leakage and relative-phase target, not yet full active-column restoration.

## What a real control alone cannot accomplish

There is a useful exact baseline at fixed leading waveform. With $`u`$ real define

```math
C=\int_0^T e^{i\delta t}\cos\theta(t)\,dt,\qquad
V=\int_0^T e^{i\delta t}u(t)\sin\theta(t)\,dt.
```

The mean of the two sector leakage coefficients is

```math
\frac{|F_+(T)|^2+|F_-(T)|^2}{2}=|C|^2+|V|^2.
```

This follows from $`F_+=C-iV`$ and $`F_-=C^*-iV^*`$. The worst-sector coefficient is at least this mean, and $`u=0`$ attains worst-sector coefficient $`|C|^2`$. Thus no common real waveform improves the first-order minimax leakage coefficient over that baseline, for the chosen leading resonant pulse.

For a constant pulse $`g_0=g=\pi/T`$ and $`0\lt \delta T\lt \pi`$, direct integration gives

```math
C=\frac{i\delta(1+e^{i\delta T})}{\delta^2-g^2}\neq0.
```

At $`\delta T=\pi`$, the limiting value is $`C=T/2`$, again nonzero. If the label were known, the real constant $`u=-s\delta/g`$ would cancel the corresponding first-order amplitude: integrate the derivative of $`\sin(gt)`$ against the phase factor to verify this. The obstruction for a common real waveform is therefore due to the inaccessible signed label, not due to an inability to cancel leakage in a separately calibrated sector.

Complex control can close first-order leakage even below the phase threshold: choose any smooth clamped $`y`$ with the prescribed second derivative endpoint data and use the imaginary control formula above. The extra constraint $`Q(y)=0`$, not the first-order closure itself, is what fails.

The [peak-control cost theorem](control-cost.md) sharpens this existence result for a constant leading resonant pulse: the minimum auxiliary peak amplitude diverges at order $`(\delta T-\pi)^{-1}`$ as the threshold is approached from above.
