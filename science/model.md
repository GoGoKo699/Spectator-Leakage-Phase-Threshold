# Model and operational target

A resonant cyclic gate uses an auxiliary level as part of an intended excursion. An additional, unintended level can couple to that excursion. Suppose the energy of the unintended level depends on a second quantum system whose state is not available to the controller. The question is whether one waveform can suppress that leakage *and* remove the phase information it would leave in the inaccessible system.

## Three-level dynamics in two invariant sectors

The active computational level is $`|c\rangle`$, the intended gate auxiliary is $`|a\rangle`$, and the unwanted leakage level is $`|l\rangle`$. A separate two-dimensional label has orthogonal states $`|+\rangle`$ and $`|-\rangle`$. This label is not the leakage level. It is preserved by the Hamiltonian but can be in an arbitrary coherent quantum state or entangled with a reference.

Set $`\hbar=1`$. In the sector labelled by $`s\in\{+1,-1\}`$, consider the effective Hamiltonian

```math
\begin{aligned}
H_s(t)&=g(t)X_{ca}+s\delta P_l+\varepsilon V(t),\\
X_{ca}&=|c\rangle\langle a|+|a\rangle\langle c|,\\
P_l&=|l\rangle\langle l|,\\
V(t)&=|l\rangle\langle c|+u(t)|l\rangle\langle a|
+\text{h.c.}
\end{aligned}
```

Here $`\delta>0`$ is the known magnitude of the opposite detunings. The signed detuning is unknown as a classical branch and, more generally, is coherently controlled by the inaccessible label. The direct coupling $`\varepsilon`$ is a fixed small real frequency; its sign can be absorbed into the leakage basis state. The real resonant pulse $`g(t)`$ connects the active level to its gate auxiliary, while the dimensionless complex waveform $`u(t)`$ controls the auxiliary-to-leakage coupling relative to the fixed direct coupling.

The complete Hamiltonian is block diagonal:

```math
H(t)=\sum_{s=\pm1}|s\rangle\langle s|\otimes H_s(t).
```

The same $`g`$ and $`u`$ act in both blocks; the controller cannot read, reset, or flip the label. The direct coupling and conditional leakage detunings cannot be varied. No independent diagonal control on the active or gate-auxiliary level is available. Thus the result does not bound protocols with additional longitudinal or sector-selective controls.

We write the leading real resonant waveform as $`g_0(t)`$ and set

```math
\theta(t)=\int_0^t g_0(r)\,dr,
\qquad
\theta(0)=0,\qquad\theta(T)=\pi.
```

At zero leakage coupling this pulse performs one complete resonant excursion, returning the active level with sign minus. The duration $`T`$ is fixed for each protocol. Waveforms are bounded or, for the leading resonant term, at least integrable, assuring a continuous leading angle. In the existence results the bound on $`u`$ may depend on the chosen detuning and duration but not on the perturbation parameter. In particular, there is no assumed uniform amplitude cap across all durations.

## Two notions of successful cancellation

**Leakage and relative-phase cancellation.** The leading unwanted amplitude on the leakage level is first order in $`\varepsilon`$. After its cancellation, a relative active return phase between the two label sectors can still occur at second order. The [threshold theorem](threshold.md) characterizes when both coefficients can vanish simultaneously, with no need to vary the nominal resonant area.

**Full active-column restoration.** The stronger requirement is

```math
\max_{s=\pm1}\big\|U_s(T)|c\rangle+|c\rangle\big\|
=O(\varepsilon^3)
```

at fixed $`T,\delta`$ as $`\varepsilon\to0`$. All second-order errors of the active column must vanish, including any common active return phase and auxiliary amplitude. For this target we allow a shared second-order area correction:

```math
g(t)=g_0(t)+\varepsilon^2 g_2(t),\qquad
\eta=\int_0^T g_2(t)\,dt,
```

with finite real $`\eta`$ independent of the label and perturbation parameter. The [full-return construction](full-return.md) proves that this stronger task has the same sharp boundary.

For both tasks the perturbation series concerns fixed control choices, not exact cancellation at arbitrary finite coupling. A waveform that attains a perturbative threshold need not satisfy a target amplitude bound, bandwidth bound, or hardware coherence-time constraint. The [peak-control cost theorem](control-cost.md) compares the minimum auxiliary waveform amplitude for both tasks near the threshold, under a fixed constant leading resonant pulse.

## Ideal coherent gate embedding

For a reduced CZ model, identify the active level with the computational state to receive phase minus, and take the three other computational states to be inert under the resonant pulse, leakage controls and area correction. These inert logical columns are a modeling assumption. Under this assumption full active-column restoration implements the intended logical isometry, with the same operator-norm error uniformly on states of the inaccessible label and any reference system.

The [physical interpretation](physical-meaning.md) explains how opposite detuning sectors may arise and why a population-only leakage objective is not a coherent-gate certificate.
