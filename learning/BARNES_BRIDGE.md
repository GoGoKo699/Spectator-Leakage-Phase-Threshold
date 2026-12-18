# From geometric error curves to the spectator leakage–phase threshold

The selected educational anchor is **Edwin Barnes, Fernando A. Calderon-Vargas,
Wenzheng Dong, Bikun Li, Junkai Zeng and Fei Zhuang, _Dynamically corrected
gates from geometric space curves_**, Quantum Science and Technology 7,
023001 (2022). The [published article](https://doi.org/10.1088/2058-9565/ac4421)
appeared on 10 January 2022. Section references here point to the
[author-hosted published PDF](https://www1.phys.vt.edu/~efbarnes/Barnes_2022_Quantum_Sci._Technol._7_023001.pdf);
the [arXiv record](https://arxiv.org/abs/2103.16015) gives another route to
the same source.

The review teaches the relation between geometric trajectories,
interaction-picture perturbation theory, and corrected gates. This project
uses related reasoning for a distinct three-level, two-sector model.
Its conditional detunings, clamped oscillator identity, strict duration
threshold, peak-cost analysis and full-column construction are developed
in the project's scientific account.

## Targeted reading from the single anchor

| Project use | Barnes et al., published version | What to bring into the project |
|---|---|---|
| M01–M08: dynamics and return errors | [Section 2.1, equations (1)–(3), PDF pp. 4–5](https://www1.phys.vt.edu/~efbarnes/Barnes_2022_Quantum_Sci._Technol._7_023001.pdf#page=4) | Expand about desired motion in an interaction picture; distinguish perturbative orders. |
| M09–M10, M13–M17: closure | [Section 2.1, Figures 2–3, PDF p. 5](https://www1.phys.vt.edu/~efbarnes/Barnes_2022_Quantum_Sci._Technol._7_023001.pdf#page=5) | The leading error primitive is a trajectory; cancellation is endpoint closure. |
| M16–M20: second-order geometry | [Sections 2.1–2.2, equation (13), Figure 7, PDF p. 9](https://www1.phys.vt.edu/~efbarnes/Barnes_2022_Quantum_Sci._Technol._7_023001.pdf#page=9) | Second-order error can survive closure; signed area records another constraint. |
| M12, M22–M24: inverse design | [Section 2.1, Figure 5, PDF pp. 6–7](https://www1.phys.vt.edu/~efbarnes/Barnes_2022_Quantum_Sci._Technol._7_023001.pdf#page=7) | Design geometry before recovering control; account for amplitude bounds. |
| M25–M30: multilevel constraints | [Section 4.1, equations (16)–(21), PDF pp. 11–13](https://www1.phys.vt.edu/~efbarnes/Barnes_2022_Quantum_Sci._Technol._7_023001.pdf#page=11) | Larger spaces and several simultaneous error constraints require separate treatment. |

PDF page numbers count the title page as page 1. Printed article page numbers
differ by one. The [30-milestone map](MILESTONES.md) gives the common route;
the single source is a focused reference, not an assignment to read the whole
review first.

## Notation and changes in model

| Anchor | Project | Distinction |
|---|---|---|
| Resonant drive envelope Ω(t) | Leading real pulse g₀(t) | In the active/auxiliary subspace g₀ plays the role of Ω/2. |
| Quasistatic error strength ε | Weak leakage coupling ε | The anchor's simple two-level example has a transverse noise term. Our perturbation couples an additional leakage level. |
| Desired evolution U_c(t) | Leading block evolution U₀,s(t) | The leading evolution includes the signed leakage detuning. |
| First-order curve g₁(t) | Primitive F_s(t) of a leakage link | The project tracks one active column across two coherent sectors. |
| Second-order signed area | Relative phase from J₊ and J₋ | The two-sector phase becomes a signed quadratic form; general area cancellation does not give its sign. |
| Arc length in the basic planar construction | Physical time t | The project's error primitive need not have constant speed. |
| Control strength constraint | Bounded waveform u(t) | Bounded at each chosen duration differs from one uniform hardware cap. |

The review's perturbative noise term is not the conditional detuning δ.
Here δ is a fixed positive frequency and the two sectors have opposite
signs. Only ε tends to zero with the other parameters and the selected
waveforms fixed.

## A cyclic gate and a coherent spectator

The two orthogonal spectator blocks are labelled by s = +1 and s = −1.
The same controls act on both. With levels c, a, l, their Hamiltonian is

```math
H_s(t)=g(t)(|c\rangle\langle a|+|a\rangle\langle c|)
+s\delta|l\rangle\langle l|
+\varepsilon\bigl(|l\rangle\langle c|
+u(t)|l\rangle\langle a|+\mathrm{h.c.}\bigr).
```

Writing g₀ for the leading real pulse (before any area correction), the unperturbed active column evolves as

```math
U_{0,s}(t)|c\rangle=\cos\theta(t)|c\rangle
-i\sin\theta(t)|a\rangle,\qquad
\theta(t)=\int_0^t g_0(r)\,dr.
```

At final area π it returns to minus c in both sectors. A full multiqubit
gate would additionally require the behavior of the other logical columns.

For illustration, prepare a balanced coherent superposition of
the spectator labels, with the active state c. Suppose the active state
returns with unit probability in both sectors but with phases φ₊, φ₋.
Up to a common phase the spectator state becomes

```math
\frac{|+\rangle+e^{i(\phi_--\phi_+)}|-\rangle}{\sqrt{2}}.
```

Measurement in the original balanced-superposition basis now succeeds
with probability cos²((φ₋−φ₊)/2). Thus perfect return populations need not
preserve spectator coherence. This illustration assumes no residual
population; the project cancels perturbative coefficients rather than
claiming exact finite-coupling return. See the
[precise model](../science/model.md) and
[physical interpretation](../science/physical-meaning.md).

## Closed error curves and the second-order integral

Section 2.1 of the anchor gives a useful starting picture: move to the
frame generated by the desired drive, integrate the perturbation, and
design the trajectory so that its endpoint cancels the leading error.
The project has two primitives because the detuning has two signs.

```math
f_s(t)=e^{is\delta t}\bigl(\cos\theta(t)-iu(t)\sin\theta(t)\bigr),
\qquad F_s(t)=\int_0^t f_s(r)\,dr.
```

The leading leakage amplitude is proportional to ε F_s(T). Joint
first-order cancellation is the pair F₊(T) = F₋(T) = 0, not a condition
on averaged leakage populations. The second-order return integral is

```math
J_s=\int_0^T f_s(t)^*F_s(t)\,dt.
```

Because F_s' = f_s and F_s(0) = 0, differentiation of the squared
magnitude of the primitive gives

```math
2\mathrm{Re}\,J_s=|F_s(T)|^2.
```

For the closed complex curve, the imaginary part is a signed planar
area (up to its orientation and factor convention). Writing F_s = X_s+iY_s,

```math
\mathrm{Im}\,J_s
=\int_0^T (Y_s X_s'-X_sY_s')\,dt.
```

Thus closure controls the real part, but leaves an independent phase
integral. The geometric intuition is inherited. The actual paired-detuning
model and relative-phase condition are different from the anchor's
single-qubit illustration. The [threshold proof](../science/threshold.md)
derives the specific conventions and identities used here.

## From two Fourier moments to one signed functional

Write u = v+iw with real v,w and set

```math
h=\cos\theta+w\sin\theta,\qquad k=v\sin\theta.
```

Then f_s = exp(isδt)(h−ik). Vanishing of both leakage moments gives
a separate zero Fourier moment for each real forcing h,k, by adding and
subtracting the plus-sector closure and the conjugate minus-sector closure.

For either real forcing q introduce a new trajectory

```math
y_q(t)=\int_0^t\sin(\delta(t-r))q(r)\,dr.
```

Differentiation gives

```math
y_q''+\delta^2y_q=\delta q,\qquad y_q(0)=y_q'(0)=0.
```

The zero Fourier moment also gives y_q(T) = y_q'(T) = 0. The oscillator
trajectory is *clamped* at both endpoints. Integration by parts, with no
boundary term, yields

```math
S_q=\int_0^T q(t)y_q(t)\,dt
=\frac{\delta^2\int_0^T y_q^2\,dt-
\int_0^T(y_q')^2\,dt}{\delta}.
```

Expansion of the ordered return integrals in the two sectors relates
the leading relative-phase coefficient to 2(S_h+S_k); the relative return
phase here means plus-sector minus minus-sector phase. The terms have
signs, unlike leakage probabilities.

This signed functional is a project-specific step. Neither ordinary
geometric closure nor the basic two-level area formula supplies it
without the paired-detuning Hamiltonian.

## Why π is a strict duration threshold

Every trajectory vanishing at the two endpoints obeys

```math
\int_0^T(y')^2\,dt\ge
\left(\frac{\pi}{T}\right)^2\int_0^T y^2\,dt.
```

A familiar way to understand this Dirichlet Poincaré inequality is to
expand in sine modes. For a smooth function obeying the endpoint conditions
each mode contributes a nonnegative norm squared and its derivative has
frequency at least π/T. Equality selects only the first sine mode.

For δT < π, every nonzero trajectory has strictly negative S; nothing
positive is available to balance the sum. At equality the first sine mode
has nonzero endpoint slopes, contrary to the clamped conditions. The h
forcing cannot vanish identically: cos θ starts at 1 and the bounded
auxiliary control multiplies sin θ. Thus phase cancellation is impossible
after leakage closure at or below this duration.

For δT > π, a smooth interior approximation to the first sine mode
can make S positive, while more rapidly oscillating trajectories can make
it negative. This provides sign freedom for constructing a waveform
above the threshold. The construction must also enforce the physical
endpoint conditions. See [the complete threshold proof](../science/threshold.md).

## Inverse control and the remaining column

For the constant leading resonant pulse g₀ with area π, restrict the
auxiliary control to u = iw. Construct a real clamped trajectory y
whose endpoint second derivatives equal δ and −δ. Recover the forcing
and imaginary quadrature as

```math
h=\frac{y''+\delta^2y}{\delta},
\qquad
w=\frac{h-\cos\theta}{\sin\theta}.
```

Matched endpoints keep w bounded even though sin θ vanishes at the two
ends. This design-from-trajectory idea connects to the anchor's geometric
control framework, but the oscillator and phase constraints are specific
to this model.

A bounded waveform for each duration is not the same as a uniform bound
above the threshold. The [control-cost analysis](../science/control-cost.md)
proves a matched auxiliary peak-control order Θ((D−π)⁻¹) for the
phase/leakage subtask at fixed constant leading pulse g₀, where D = δT.

Nor does vanishing S alone finish the active column. In the purely imaginary
construction the second-order auxiliary-return coefficient contains a
common imaginary term and a sector-odd integral. The
[full-return proof](../science/full-return.md) uses reflection parity and a
linear adjustment to enforce that integral while retaining S = 0. A shared
order-ε² area change removes the remaining common imaginary term. This is
not a pair of spectator-selective operations. It cannot eliminate unequal
auxiliary amplitudes. The [full-column cost theorem](../science/control-cost.md)
uses this extra differential condition to derive the stronger matched
Θ((D−π)⁻²) auxiliary peak divergence near the same threshold, again for
constant leading g₀ with the shared area trim separately available.

The two cost proofs exploit the spectral estimate confining clamped
trajectories near the first Dirichlet mode. Their constructive upper bounds
cut off that mode in endpoint layers of length proportional to D−π. For
full return a larger antisymmetric modification enforces the extra integral.
These are coefficient-cancellation laws for minimum 1 + ‖u‖∞, not bounds on
trim magnitude, bandwidth or a joint near-threshold and finite-coupling error.

## Read the scientific limits together

Sections 2 and 4 of the anchor teach geometric error cancellation and the
importance of allowed controls in multilevel settings. The strict π
statement is more specific: paired opposite leakage detunings, a shared
cyclic leading pulse, fixed direct leakage link and bounded common
auxiliary link. It concerns specified perturbative orders, with a shared
area trim for full-column return, and does not allow individually
addressing the two sectors. Controls or Hamiltonians outside this model
may not satisfy these hypotheses.

Close the route with [M30](MILESTONES.md), the
[physical interpretation](../science/physical-meaning.md),
[related work](../references/RELATED_WORK.md) and
[finite checks](../verification/README.md). The single educational anchor
supplies the conceptual tools; it does not certify the project's new
theorem or turn a restricted control model into a universal hardware
speed limit.

