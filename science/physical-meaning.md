# Physical meaning and scope

The model separates two processes that a population-only leakage measurement does not distinguish:

1. Population reaches a leakage level during a cyclic gate, then returns to the gate subspace.
2. The virtual excursion changes the phase of a coherent degree of freedom that the controller cannot address.

The second process can survive even when the first-order leakage amplitude is exactly canceled. The [threshold](threshold.md) quantifies this distinction for a fixed effective interface.

## A coherent spectator is not a classical calibration choice

Suppose the inaccessible label starts in $`|\chi\rangle=\alpha|+\rangle+\beta|-\rangle`$, with both sectors allowed. The block-diagonal Hamiltonian evolves an active input as

```math
|\chi\rangle|c\rangle\longmapsto
\alpha|+\rangle U_+(T)|c\rangle
+\beta|-\rangle U_-(T)|c\rangle.
```

In the leakage-closed regime, to second order the active component is

```math
-\sum_{s=\pm1}c_s e^{i\varphi_s}|s\rangle|c\rangle,
\qquad
\varphi_s=-\varepsilon^2\mathrm{Im}J_s+O(\varepsilon^4),
```

up to the higher-order change of magnitude and possible second-order auxiliary amplitude, where $`c_+=\alpha`$ and $`c_-=\beta`$. Measuring only the active-component population does not reveal the phase difference $`\Delta\varphi=\varphi_+-\varphi_-`$.

For example, if the active component is compared with an untouched logical state in a coherent input superposition, the relative phase is conditional on both the gate's computational state and the inaccessible label. It is not merely an irrelevant global phase. The ideal phase gate in this reduced model applies minus to the active level and leaves the label unchanged. A population measurement can verify return probabilities but cannot by itself certify that coherent operation.

The exact phase identity under first-order leakage closure is

```math
\Delta\varphi
=2\varepsilon^2(S_h+S_k)+O(\varepsilon^4).
```

When $`\delta T\leq\pi`$, both quadratic forms have the same nonpositive sign, and one is strictly negative. The two label sectors consequently retain a relative phase at order two, even though a leakage-population objective can have no order-two term after closure.

A common phase applied only to the active level cannot change the difference between the two phases. Measuring the label and calibrating separately would alter the task and could destroy its coherence with other systems. A separate label rotation, even if allowed, would have to be valid on both the active and the inert computational columns; canceling a conditional phase by rotating the label alone would create a phase on the inert columns in this model.

## A plausible effective realization of opposite detunings

Three-level models of superconducting cyclic phase gates arise near spectral collisions. For example, a computational state of two gate qubits and an initially unexcited spectator, $`|110\rangle`$, can couple to an intended higher-excitation gate auxiliary $`|020\rangle`$ and an unwanted spectator-containing state $`|011\rangle`$. The effective three-level Hamiltonian of [Wang et al., arXiv:2507.14531v2](https://arxiv.org/html/2507.14531v2) has just such active, auxiliary and spectator levels, with real direct and coupler-mediated interaction coefficients. Its specific couplings depend on the spectator state. Their Supplement I.6 studies arbitrary spectator initialization and a compromise setting that reduces mean and worst-case population leakage.

Our model instead posits an additional protected, frozen two-level degree of freedom whose state shifts the energy of the leakage level. One schematic way this could arise is dispersive coupling to a fourth neighboring qubit. Write the excitation number of the original spectator mode as $`n_S`$ and the occupation of the fourth qubit as $`n_L=(I+Z_L)/2`$ in a suitable basis convention. A dispersive cross-Kerr term

```math
H_{\mathrm{disp}}=\chi\, n_L\otimes n_S
```

acts differently on the three selected gate states. The original spectator is unoccupied in the active and gate-auxiliary levels but occupied in the leakage level. Restricted to their three-dimensional span, $`n_S=P_l`$. Consequently

```math
H_{\mathrm{disp}}
=\frac{\chi}{2}I_L\otimes P_l
+\frac{\chi}{2}Z_L\otimes P_l.
```

If a known nominal leakage detuning is calibrated to cancel the mean term, the two conditional leakage energies are opposite, with magnitude $`\delta=|\chi|/2`$ after relabelling if necessary. The fourth qubit is distinct from the original leakage spectator mode and does not exchange population in this ideal dispersive reduction. Its state may nevertheless be coherent and inaccessible.

The other ingredients are a leading resonant coupling between the active and intended gate-auxiliary levels, a small direct leakage coupling, and an adjustable second leakage pathway. Access to a complex quadrature of the adjustable pathway is an additional ideal control assumption; a real static tunable coupler does not automatically provide it. A weak, phase-controlled modulation can motivate considering a complex effective matrix element, but deriving a realizable modulation and its additional terms requires a separate hardware-specific analysis.

This is a **schematic Hamiltonian realization**, not a fit to a reported circuit, a claim about its coupling symmetry, or a claim that arbitrary pulse shapes are achievable on that circuit. A device with sector-dependent matrix elements, additional conditional energy shifts, relaxation, or correlated fluctuations may require a different model and can have a different threshold. Any known free evolution of the frozen neighboring qubit should be included in the target or removed by a common choice of rotating frame; no physical sector-dependent correction is assumed.

## What the full-column result adds

Above the strict boundary, [full-return restoration](full-return.md) eliminates not only the relative phase but each active second-order return coefficient. It also makes the auxiliary coefficient common and purely imaginary, allowing one shared order-two resonant area correction. With these resources,

```math
\max_{s=\pm1}\big\|U_s(T)|c\rangle+|c\rangle\big\|
=O(\varepsilon^3).
```

This is an operator-norm statement on the active input subspace, not simply a leakage-probability estimate. If other logical columns remain inert throughout the controls, it becomes a coherent CZ isometry estimate on the entire logical input subspace with either label or arbitrary label superpositions.

For a fixed nonzero detuning and duration above the boundary, the waveforms constructed in the proof are individually bounded. A threshold in the existence of such waveforms is not the same as a hardware time-optimal pulse with a fixed amplitude or bandwidth budget. Practical feasibility must retain the limits on these controls and the resulting higher-order and decoherence errors. The strict boundary characterizes the restricted two-sector control problem and does not imply an unrestricted quantum speed limit.

For this reason the [peak-control cost](control-cost.md) matters independently of feasibility. With a constant leading resonant pulse, the full-column objective requires auxiliary amplitude of order $`(\delta T-\pi)^{-2}`$, compared with the order $`(\delta T-\pi)^{-1}`$ for leakage and relative phase alone. These are near-boundary resource laws for exact perturbative coefficient cancellation, not finite-coupling error guarantees.
