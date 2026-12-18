# Project understanding map: 30 milestones

This exactly **30-milestone** map follows the scientific question of preserving coherence during a cyclic gate with a hidden spectator label. It is defined by the project and common to every reader. The **12 background/preliminaries milestones** develop the control, perturbation and functional-analysis framework, while the **18 narrative/innovation milestones** connect the common-control obstruction, matching constructions and resource interpretation. The latter phase has more room because the phase/leakage criterion and complete active-column return require different constructions. The scientific pages remain authoritative for theorem domains and proofs.

Use the [learning route](README.md) and its single source bridge alongside this map. Each milestone gives a central question, an understanding target, prerequisites, conceptual connection and scientific references. Specialist calculations remain in the scientific pages.

## Route through the project

| Phase | Milestones | Connection established |
|---|---|---|
| Background/preliminaries | M01–M04 | Evolution, spectator blocks, three levels, cyclic return |
| Background/preliminaries | M05–M08 | Perturbation theory, interaction pictures, leakage and phase |
| Background/preliminaries | M09–M12 | Fourier closure, oscillator variables, Dirichlet inequality, model |
| Narrative/innovation | M13–M20 | Joint closure, signed phase, strict duration obstruction |
| Narrative/innovation | M21–M24 | Two quadratures, inverse control, the first peak-cost law |
| Narrative/innovation | M25–M28 | Full-column return, parity, common trim and the second peak-cost law |
| Narrative/innovation | M29–M30 | Verification and qualified scientific consequence |

## Phase I: background/preliminaries

### M01 Unitary evolution and coherent phases

**Central question.** What does a controlled Hamiltonian do to a quantum state?

**Understanding target.** Interpret Schrödinger evolution as norm preserving; distinguish complex amplitude from its squared magnitude and a relative phase from a global phase.

**Prerequisites.** None within this map..

**Conceptual connection.** A pulse can return the original population while changing a phase observable against another amplitude.

**Canonical sources.** [Model and theorem domains](../science/model.md); [Physical meaning](../science/physical-meaning.md).

### M02 A conserved coherent label

**Central question.** How can an inaccessible label change dynamics without itself being changed?

**Understanding target.** Read the two orthogonal spectator sectors s = +1 and s = −1 as blocks of a joint unitary. A superposition experiences both blocks, not a classical draw followed by separate correction.

**Prerequisites.** M01.

**Conceptual connection.** Different active-state phases in the two blocks affect a coherent superposition. Sector-selective correction is an additional unavailable operation.

**Canonical sources.** [Model and theorem domains](../science/model.md); [Physical meaning](../science/physical-meaning.md).

### M03 The three levels and their couplings

**Central question.** Which transfers are intentional and which are leakage?

**Understanding target.** Identify active state c, intentional auxiliary a, and unwanted leakage level l. Understand the leading resonant c–a link, the weak c–l link and adjustable complex a–l link.

**Prerequisites.** M01–M02.

**Conceptual connection.** A spectator energy shift changes the leakage detuning without providing control over or access to the spectator label.

**Canonical sources.** [Model and theorem domains](../science/model.md).

### M04 A cyclic resonant pulse

**Central question.** How can an excursion through the auxiliary implement a phase gate?

**Understanding target.** Understand the resonant angle as the time integral of the real pulse; a final angle π returns c with sign −1 in the unperturbed block.

**Prerequisites.** M01, M03.

**Conceptual connection.** The active phase is meaningful relative to other logical columns, while excursion into an intended auxiliary is not by itself leakage.

**Canonical sources.** [Model and theorem domains](../science/model.md); [Physical meaning](../science/physical-meaning.md).

### M05 Weak-coupling expansions

**Central question.** What should be compared as an unwanted coupling becomes small?

**Understanding target.** Interpret expansions in ε with detuning, duration and bounded controls fixed; distinguish first-order amplitude, second-order phase/amplitude and leakage probability.

**Prerequisites.** M01, M03–M04.

**Conceptual connection.** An amplitude of order ε has probability of order ε². Its cancellation need not cancel an independent second-order phase.

**Canonical sources.** [Model and theorem domains](../science/model.md); [Phase/leakage threshold](../science/threshold.md).

### M06 Interaction picture and Dyson products

**Central question.** How is the strong resonant motion separated from the weak perturbation?

**Understanding target.** Use exact leading evolution to transform weak links into the interaction picture; understand the first integral and the time-ordered second integral.

**Prerequisites.** M04–M05.

**Conceptual connection.** Both leading leakage and return errors are obtained from the same rotating couplings, with bounded waveforms controlling the remainder.

**Canonical sources.** [Model and theorem domains](../science/model.md); [Phase/leakage threshold](../science/threshold.md).

### M07 Real and imaginary coupling quadratures

**Central question.** What does a complex auxiliary control add?

**Understanding target.** Decompose the auxiliary-to-leakage coupling into real and imaginary quadratures; include the Hermitian conjugate link. Distinguish two quadratures from two independently controllable sectors.

**Prerequisites.** M03, M06.

**Conceptual connection.** A complex waveform can shape both interference quadratures while acting identically in the two spectator blocks.

**Canonical sources.** [Model and theorem domains](../science/model.md); [Phase/leakage threshold](../science/threshold.md).

### M08 Return amplitude, phase, and leakage

**Central question.** How can three distinct criteria describe one final column?

**Understanding target.** Distinguish unwanted leakage, residual intentional auxiliary and the complex coefficient of the desired active state. Compare the two return phases once the active amplitudes are nonzero.

**Prerequisites.** M02, M05–M06.

**Conceptual connection.** Neither vanishing leading leakage nor equal return phases alone establishes full second-order column return.

**Canonical sources.** [Model and theorem domains](../science/model.md); [Full-column return](../science/full-return.md).

### M09 Fourier moments and closure

**Central question.** Why does a moment against an oscillation govern first-order cancellation?

**Understanding target.** Interpret an oscillatory integral as the accumulated amplitude of a detuned transition, and a zero moment as destructive interference at the final time.

**Prerequisites.** M06–M07.

**Conceptual connection.** A common pulse can be posed as a trajectory whose leading amplitude closes at both signs of the detuning.

**Canonical sources.** [Phase/leakage threshold](../science/threshold.md).

### M10 A forced oscillator and endpoint conditions

**Central question.** How can a time integral be replaced by a differential equation?

**Understanding target.** Read the sine-kernel convolution as the zero-initial-data solution of a driven harmonic oscillator. Differentiation relates a vanishing Fourier moment to closure of both oscillator position and derivative.

**Prerequisites.** M09.

**Conceptual connection.** The control problem can be studied by trajectory geometry rather than by directly optimizing a complex waveform.

**Canonical sources.** [Phase/leakage threshold](../science/threshold.md).

### M11 Dirichlet inequality and reflection parity

**Central question.** What does a fixed interval imply about the derivative energy of a trajectory?

**Understanding target.** Interpret the Dirichlet Poincaré inequality, its first sine-mode equality case, and the higher first frequency in the reflection-antisymmetric subspace.

**Prerequisites.** M10.

**Conceptual connection.** Derivative closure can exclude an otherwise optimal equality mode. Reflection parity also makes mixed symmetric/antisymmetric integrals vanish.

**Canonical sources.** [Phase/leakage threshold](../science/threshold.md); [Full-column return](../science/full-return.md).

### M12 The complete operational question

**Central question.** Which resources and target are fixed before a control claim is meaningful?

**Understanding target.** Combine paired detunings, cyclic pulse area, common bounded control, weak coupling, inaccessible label, and perturbative targets. Distinguish a waveform bounded at each fixed duration from one satisfying a uniform hardware cap.

**Prerequisites.** M01–M11.

**Conceptual connection.** Identify a dimensionless timing problem within a restricted physical model rather than an unrestricted multilevel-gate speed limit.

**Canonical sources.** [Model and theorem domains](../science/model.md); [Physical meaning](../science/physical-meaning.md).

## Phase II: narrative/innovation

### M13 Two rotating leakage links

**Central question.** Which interaction-picture coupling governs an active-state column?

**Understanding target.** Reconstruct the two transformed links f_s and β_s from leading resonant rotation and the detuning sign; only the oscillatory factor depends on s.

**Prerequisites.** M03–M07.

**Conceptual connection.** Both cancellation targets inherit the interference of the weak links.

**Canonical sources.** [Model and theorem domains](../science/model.md); [Phase/leakage threshold](../science/threshold.md).

### M14 The leading leakage amplitude

**Central question.** How do two labels constrain a single control?

**Understanding target.** Define F_s as the primitive of f_s; requiring both terminal F_s values to vanish is an amplitude-level cancellation condition.

**Prerequisites.** M05, M09, M13.

**Conceptual connection.** Different spectator sectors are orthogonal and cannot use interference between their leakage populations to hide failure in one block.

**Canonical sources.** [Phase/leakage threshold](../science/threshold.md).

### M15 Real forcings from two closures

**Central question.** Why do two real waveform moments matter for a complex control?

**Understanding target.** Resolve u = v + iw into h = cos θ + w sin θ and k = v sin θ. Show how joint closure at both detuning signs makes each real forcing's Fourier moment zero.

**Prerequisites.** M07, M09, M14.

**Conceptual connection.** A hidden sign does not permit the quadratures to cancel one another's closure failures independently.

**Canonical sources.** [Phase/leakage threshold](../science/threshold.md).

### M16 The second-order return phase

**Central question.** What remains after first-order leakage closes?

**Understanding target.** Interpret J_s as the ordered return integral of the transformed coupling against its primitive. Its real part is determined by the leakage closure, while the imaginary part can survive.

**Prerequisites.** M06, M08, M14.

**Conceptual connection.** Two otherwise successful population-return experiments can differ in phase relative to the spectator.

**Canonical sources.** [Phase/leakage threshold](../science/threshold.md); [Physical meaning](../science/physical-meaning.md).

### M17 Clamped oscillator trajectories

**Central question.** What does closure at both signs imply geometrically?

**Understanding target.** Associate h and k with the two sine-kernel trajectories. Each has vanishing value and first derivative at both ends.

**Prerequisites.** M10, M15.

**Conceptual connection.** Joint leakage cancellation requires more than matching oscillator positions at the endpoints.

**Canonical sources.** [Phase/leakage threshold](../science/threshold.md).

### M18 The signed quadratic phase functional

**Central question.** Why does phase depend on displacement energy versus derivative energy?

**Understanding target.** Use the forced oscillator equation and integration by parts to express S(y) as the displacement norm squared times δ minus the derivative norm squared divided by δ. Relative phase is determined by the sum of the two functionals.

**Prerequisites.** M10, M16–M17.

**Conceptual connection.** Endpoint closure removes the boundary term. The remaining sign test is independent of pulse shape.

**Canonical sources.** [Phase/leakage threshold](../science/threshold.md).

### M19 An impossible cancellation window

**Central question.** Why can a short interval prevent any waveform from cancelling the phase?

**Understanding target.** Apply the Dirichlet inequality to each trajectory: when δT < π, each nonzero trajectory contributes a negative functional.

**Prerequisites.** M11, M17–M18.

**Conceptual connection.** Cancellation among nonpositive terms cannot restore spectator coherence. This is a waveform-independent obstruction in the stated model.

**Canonical sources.** [Phase/leakage threshold](../science/threshold.md).

### M20 The threshold endpoint is excluded

**Central question.** Why is the inequality strict?

**Understanding target.** At δT = π, equality requires the first sine mode, incompatible with derivative closure unless zero. Bounded auxiliary controls and zero initial pulse area prevent h from vanishing identically.

**Prerequisites.** M11, M15, M17, M19.

**Conceptual connection.** The physical forcing excludes the trivial zero trajectory; adding both quadratures does not make the endpoint feasible.

**Canonical sources.** [Phase/leakage threshold](../science/threshold.md).

### M21 The limit of real-only calibration

**Central question.** What changes if only the real auxiliary quadrature can be varied?

**Understanding target.** Distinguish the fixed direct-link leakage moment from the controllable moment. Their two-sector mean square contains a sum of norms, without a shared cross term that cancels both.

**Prerequisites.** M07, M14–M15.

**Conceptual connection.** A sector-specific real control can cancel known-detuning leakage; that does not make it a common coherent-sector control.

**Canonical sources.** [Phase/leakage threshold](../science/threshold.md); [Physical meaning](../science/physical-meaning.md).

### M22 Inverting the trajectory equation

**Central question.** How does a selected oscillator trajectory become an actual bounded waveform?

**Understanding target.** For constant leading pulse and purely imaginary auxiliary control, choose a smooth clamped trajectory, compute its forcing from the oscillator equation, and divide the forcing difference from cos θ by sin θ. Match endpoint second derivatives to keep this quotient bounded.

**Prerequisites.** M15, M17–M20.

**Conceptual connection.** The inverse construction must satisfy physical endpoint conditions, not merely a Rayleigh quotient.

**Canonical sources.** [Phase/leakage threshold](../science/threshold.md); [Full-column return](../science/full-return.md).

### M23 Constructing a zero phase functional

**Central question.** Why does exceeding the threshold permit phase/leakage feasibility?

**Understanding target.** A smooth interior approximation to the first sine mode can have positive S when δT > π; sufficiently oscillatory trajectories have negative S. Follow the continuous adjustment with fixed endpoints to reach zero.

**Prerequisites.** M18, M20, M22.

**Conceptual connection.** Both signs are now available while preserving closure. Existence is not yet a small-amplitude guarantee.

**Canonical sources.** [Phase/leakage threshold](../science/threshold.md); [Peak control cost](../science/control-cost.md).

### M24 Duration and control effort

**Central question.** Does feasibility just above the threshold imply a uniformly small auxiliary waveform?

**Understanding target.** Separate existence at fixed δT > π from the peak-amplitude cost as duration approaches the threshold. Relate clamped endpoint layers to departure from the Dirichlet sine mode. For the constant leading pulse with D = δT, understand the matched Θ((D−π)⁻¹) order of minimum 1 + ‖u‖∞ for phase/leakage cancellation as D approaches π from above.

**Prerequisites.** M12, M20, M22–M23.

**Conceptual connection.** Timing and amplitude are different resources. The spectral estimate confines the trajectory close to the first mode and matched endpoint layers recover it. This peak law is not one for arbitrary leading drives.

**Canonical sources.** [Peak control cost](../science/control-cost.md); [Physical meaning](../science/physical-meaning.md).

### M25 The additional auxiliary-return constraint

**Central question.** What can fail after leakage and phase are cancelled?

**Understanding target.** Track the second-order residual auxiliary amplitude. For the purely imaginary control construction, distinguish its common imaginary term from its sector-odd term controlled by another real integral.

**Prerequisites.** M08, M16, M22–M23.

**Conceptual connection.** Full-column return needs one additional integral condition before common trimming.

**Canonical sources.** [Full-column return](../science/full-return.md).

### M26 Reflection parity and the extra integral

**Central question.** How does symmetry simplify simultaneous phase and auxiliary cancellation?

**Understanding target.** Separate symmetric and antisymmetric components, relate their parity to the weights in the auxiliary-return integral, and identify pure-parity terms that vanish.

**Prerequisites.** M11, M22, M25.

**Conceptual connection.** The mixed term exposes the linear condition needed for the full-return construction; parity also separates the phase quadratic form.

**Canonical sources.** [Full-column return](../science/full-return.md).

### M27 Full return in the first interval above the threshold

**Central question.** How is the additional auxiliary constraint satisfied when the first ordinary sine mode supplies positive phase energy?

**Understanding target.** For π < δT ≤ 2π choose a positive-functional symmetric interior component, adjust an endpoint-compatible antisymmetric part to satisfy the auxiliary integral, and scale the symmetric component to set total S to zero.

**Prerequisites.** M20, M23, M25–M26.

**Conceptual connection.** Parity-specific signs and a nontrivial linear adjustment yield full-return feasibility in the most constrained duration interval.

**Canonical sources.** [Full-column return](../science/full-return.md).

### M28 Common area trim and the full-return cost

**Central question.** How does the construction finish the active column without addressing the spectator label?

**Understanding target.** For δT > 2π the antisymmetric trajectory space allows both phase-energy signs. Use parity to enforce the extra integral and a shared order-ε² resonant area change to eliminate the remaining common imaginary auxiliary coefficient. Near δT = π, interpret the constant-leading-drive full-column peak cost Θ((D−π)⁻²), including why the differential auxiliary condition needs stronger endpoint layers.

**Prerequisites.** M04, M25–M27.

**Conceptual connection.** The trim is one common control operation, not two sector-selective corrections. It cannot remove unequal auxiliary amplitudes. The stronger cost law concerns the auxiliary link with the trim separately available, not the trim peak or bandwidth.

**Canonical sources.** [Full-column return](../science/full-return.md); [Peak control cost](../science/control-cost.md).

### M29 From perturbative coefficients to dynamics

**Central question.** How do finite examples check the mechanism without proving the threshold?

**Understanding target.** Read direct three-level evolution at several small couplings in each sector; compare leakage, relative return phase, residual auxiliary and full-column errors against the perturbative orders.

**Prerequisites.** M05, M20, M23, M28.

**Conceptual connection.** Numerical convergence can expose coefficient or waveform mistakes. General necessity and sufficiency depend on the analytical proofs.

**Canonical sources.** [Phase/leakage threshold](../science/threshold.md); [Full-column return](../science/full-return.md); [Verification guide](../verification/README.md).

### M30 The complete scientific story

**Central question.** What does the sharp threshold tell us about coherent spectator protection?

**Understanding target.** Explain the distinction between cancelling leakage for a known label and a common coherent-sector return. Connect closure, signed phase, strict timing obstruction, constructive sufficiency, the two distinct near-threshold resource laws and the extra full-return constraint.

**Prerequisites.** M12–M29.

**Conceptual connection.** The result isolates a phase-protection constraint that population-only optimization misses. It is not a universal CZ speed limit, calibrated device model, all-column gate claim or an optimal peak-effort law over arbitrary leading resonant drives.

**Canonical sources.** [Model and theorem domains](../science/model.md); [Physical meaning](../science/physical-meaning.md); [Related work](../references/RELATED_WORK.md).

