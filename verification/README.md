# Reproduce the finite checks

The script evaluates the analytical perturbation coefficients and then independently integrates the three-state Schrödinger equation, for each of the two signed detunings, using three deterministic example pulses. No external data, network access during the run, training or random seed is required.

## Run

From the repository root, using Python 3.12:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r verification/requirements.txt
python verification/verify.py
```

On Windows, use `.venv\Scripts\activate` instead of the second line. Tested dependencies are pinned in [requirements.txt](requirements.txt). The program was run with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. It prints the versions and all finite checks; the exit status is nonzero if any assertion fails.

## Cases

Time is normalized to one, and the coupling strength takes the four values 0.01, 0.005, 0.0025, and 0.00125. The two signed sectors share the same control.

| Case | Dimensionless detuning times duration | What is tested |
| --- | ---: | --- |
| Closure below the threshold | 0.8π | Both Fourier closure integrals vanish; the relative phase has a nonzero second-order coefficient. |
| Phase correction only | 1.5π | Both Fourier closure integrals and the quadratic phase coefficient vanish; auxiliary amplitude still has a nonzero second-order coefficient. |
| Full active-column return | 1.5π | Both leakage and phase cancellation plus the extra auxiliary branch condition and common area trim. The complete active-column error scales cubically, with individual and relative phases and auxiliary amplitude of fourth order in this example. |

The construction uses polynomials in centered time coordinates, as a particular explicit choice of oscillator trajectories. It checks the clamped endpoints, independent Fourier closure integrals, signed quadratic form, extra auxiliary constraints and preservation of state norm. It evaluates the removable endpoint singularities of the waveform through Taylor coefficients. The dynamical integration uses DOP853 with relative tolerance 2×10⁻¹², absolute tolerance 10⁻¹⁴, and a maximum step of 1/300, and checks both sectors at each coupling. Magnitude bounds and stability of rescaled coefficients across the tested couplings are deliberately loose enough for ordinary platform roundoff.

Representative results at coupling 0.00125:

| Quantity | Value |
| --- | ---: |
| Below threshold: relative phase divided by squared coupling | −0.00683325 |
| Phase-only: maximum auxiliary amplitude divided by squared coupling | 0.0461594 |
| Full return: maximum active-column norm error divided by cubed coupling | 62.2280 |
| Full return: relative phase divided by fourth power of coupling | 22.6906 |
| Full return: maximum auxiliary amplitude divided by fourth power of coupling | 229.466 |
| Full return: sampled peak magnitude of the auxiliary waveform | 207.294 |

The displayed peak is a sampled estimate for this pulse, not an optimized amplitude requirement. The full-return example uses a comparatively large control waveform; it is not a hardware efficiency claim.

## What the checks establish

They corroborate the coefficients and finite weak-coupling behavior for the named examples. They do not prove that cancellation below or at the threshold is impossible for every admissible waveform, that every duration above the threshold has a solution, or that a particular asymptotic resource law is optimal. Those claims require the analytical arguments in the [science account](../science/). Nor do the simulations establish exact full return for a finite coupling, a prescribed physical amplitude cap or a calibrated device Hamiltonian.
