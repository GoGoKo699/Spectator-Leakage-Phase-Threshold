# Spectator Leakage–Phase Threshold

**When does eliminating leakage also preserve the coherence of an inaccessible spectator?**

A cyclic quantum gate uses an intended auxiliary level, but can also couple
weakly to an unwanted leakage level. Suppose an inaccessible two-level label
shifts the leakage detuning by either +δ or −δ. The controller cannot read or
change that label. The same resonant drive and complex auxiliary-link waveform
must serve both sectors, even when the label is in a superposition.

First-order leakage can be cancelled in both sectors without cancelling
their second-order relative return phase. In the specified three-level
control model, the exact boundary for doing both is

```math
\boxed{\delta T>\pi.}
```

It is also the exact boundary for restoring the **full active column**
through second order, allowing a shared second-order resonant pulse-area
correction. The latter target requires the norm error

```math
\max_{s=\pm1}\|U_s(T)|c\rangle+|c\rangle\|=O(\varepsilon^3)
```

as the weak leakage coupling ε tends to zero at fixed positive δ and T.
The endpoint δT = π is impossible even with both quadratures available.

## The cost of approaching the boundary

For the **constant leading cyclic pulse** g₀ = π/T, minimize the peak
quantity 1 + ‖u‖∞ for the complex auxiliary-link waveform u over controls that
satisfy the specified perturbative cancellations. As the positive
dimensionless excess duration D − π, where D = δT, tends to zero, the optimal orders are:

| Target | Minimum peak auxiliary control |
|---|---:|
| Both leakage amplitudes and the relative phase | Θ((D−π)⁻¹) |
| Full active-column restoration, with shared area trim | Θ((D−π)⁻²) |

The additive 1 does not change the diverging peak-amplitude orders.
These are matched laws for the auxiliary link, not for
arbitrary leading pulses; the full-column law treats the shared order-two
area trim as separately available. Neither law bounds the trim magnitude,
bandwidth or finite-coupling gate error.

The mechanism is constructive. For supplied δ,T above the boundary,
design real oscillator trajectories from the two leakage-closure conditions.
Their clamped endpoints turn the relative-phase coefficient into a signed
quadratic functional. Below and at π the Dirichlet inequality forces one
sign; above π admissible trajectories attain both signs. Reconstructing the
imaginary auxiliary waveform from a zero of the functional produces the
common leakage/phase correction. The full-column construction also imposes
a separate real integral constraint and computes the common area trim.

## Read the science

Start with the [model and operational target](science/model.md), then
follow the [science reading route](science/README.md).

| To inspect | Read |
|---|---|
| The sharp boundary, including the endpoint | [Leakage and relative-phase threshold](science/threshold.md) |
| The extra constraint and shared trim | [Full active-column return](science/full-return.md) |
| Matching near-threshold resource laws | [Peak-control cost](science/control-cost.md) |
| The coherent-label distinction and reduced gate embedding | [Physical meaning and scope](science/physical-meaning.md) |
| Established control methods and closest comparisons | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |
| Numerical tests and their boundaries | [Verification](verification/README.md) |

The strict existence threshold permits a variable leading fixed-axis
resonant pulse in its converse; the constructive sufficiency uses the
constant leading pulse. The waveform may be bounded separately for each
detuning-duration pair. A uniform hardware amplitude cap is not assumed.

## Learn the project

The single educational anchor is **Barnes et al., _Dynamically corrected
gates from geometric space curves_ (2022)**. The [Barnes bridge](learning/BARNES_BRIDGE.md)
maps relevant sections and conventions to this specific control problem.

The [30-milestone map](learning/MILESTONES.md) gives 12 background/preliminaries
and 18 narrative/innovation milestones, from the basic dynamics through the
threshold, distinct peak-control costs, and full-column construction. Use
the [learning route](learning/README.md) or the [LLM reading guide](llms.txt)
to find the appropriate scientific pages.

## Reproduce the finite checks

From the repository root, create a Python virtual environment and install the
pinned verification dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r verification/requirements.txt
python verification/verify.py
```

The deterministic suite evaluates analytical perturbation coefficients and
independently integrates both three-level blocks for representative
waveforms below and above the threshold. It illustrates the distinction
between leakage closure, phase cancellation and full-column return.
See the [verification guide](verification/README.md) for cases, convergence
checks and their precise scope. The universal threshold and matched resource
orders rely on the analytical proofs, not finite examples.

## Scope

The direct leakage coupling and sector-dependent leakage energies are fixed;
there are no label-specific controls, independent diagonal controls on the gate
levels, or additional leakage channels. The proof concerns fixed-waveform
weak-coupling asymptotics. The active-column guarantee becomes a logical CZ
isometry guarantee **only under the assumption that the other logical columns
are unchanged**. The linked physical interpretation gives a schematic model
for opposite conditional detunings, not a calibrated device Hamiltonian.
No unrestricted quantum gate speed limit or exact finite-coupling return is
claimed.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

