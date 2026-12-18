# Scientific account

The project asks when one shared control can perform a cyclic active-level
return in both sectors of an inaccessible coherent label. The label changes
only the leakage detuning, taking opposite signs. The small leakage coupling
and fixed control interface permit a perturbative comparison between leakage
amplitude, relative return phase and complete active-column return.

## Results and their domains

Read [the model](model.md) first. Four results form the connected account:

| Result | Statement | Authoritative proof |
|---|---|---|
| Leakage/phase threshold | At positive detuning magnitude δ, common bounded control cancels the first-order leakage coefficient in both sectors and the second-order relative return phase iff δT > π. | [Threshold](threshold.md) |
| Full active-column threshold | With an additional shared second-order resonant area trim, the same strict boundary characterizes full active-column norm error of order ε³ at fixed δ,T. | [Full return](full-return.md) |
| Base peak-cost order | For constant leading cyclic pulse, minimum 1 + ‖u‖∞ for joint leakage/phase cancellation is Θ((D−π)⁻¹) as D = δT approaches π from above. | [Control cost](control-cost.md) |
| Full-column peak-cost order | For that same leading pulse and separately available shared trim, minimum 1 + ‖u‖∞ for full-column cancellation is Θ((D−π)⁻²). | [Control cost](control-cost.md) |

The threshold converse permits variable integrable leading drives along the
fixed resonant axis and arbitrary bounded complex auxiliary control. The
peak-cost converse fixes the constant leading pulse but also permits both
auxiliary quadratures. The constructions use an imaginary auxiliary
quadrature. A trim coefficient for the full target is real, common and
finite for each fixed pair, not uniformly bounded as the duration approaches
π. These results concern the exact Taylor-coefficient cancellation problem,
not nonperturbative control at a fixed nonzero ε.

## The proof path

1. [Hamiltonian and outputs](model.md): define the conserved label, the three
   levels, perturbative resource convention, and two distinct targets.
2. [Threshold](threshold.md): derive the first- and second-order coefficients;
   convert two Fourier closures into clamped oscillator trajectories;
   apply the signed phase identity and Dirichlet inequality to establish the
   impossibility window and construct a bounded waveform above it. The
   real-only baseline distinguishes known-detuning calibration from the
   common-control task.
3. [Full return](full-return.md): derive the auxiliary-return coefficient,
   reduce the stronger target to two real constraints, use reflection parity
   to construct a simultaneous solution, and compute one common resonant
   area trim.
4. [Control cost](control-cost.md): normalize time and separate timing
   feasibility from resource effort. Derive matched first- and second-power
   peak divergences under the constant leading drive. The stronger exponent
   uses the extra differential-auxiliary constraint.
5. [Physical meaning](physical-meaning.md): explain the coherence consequence,
   schematic signed-detuning realization, reduced logical gate embedding and
   limits of the hardware interpretation.

## Attribution, learning and reproduction

The [related-work account](../references/RELATED_WORK.md) credits established
perturbative, geometric and multilevel control methods, and compares the
actual assumptions and contributions. The [bibliography](../references/references.bib)
records the sources.

The [learning route](../learning/README.md) connects one verified pedagogical
review to the project-specific results through the source bridge and the
complete 30-milestone map. All theorem domains and their proof dependencies
remain in this scientific account.

The [verification guide](../verification/README.md) documents finite
coefficient evaluations and direct dynamical integration in both sectors.
The analytical proofs establish the universal thresholds and asymptotic
orders; finite examples do not replace their quantifiers.

Return to the [project overview](../README.md).

