"""Deterministic finite tests of the signed-detuning control model (T = 1).

This program checks selected waveforms and weak-coupling orders against the
three-level Schrödinger equation, not the universal threshold theorem.
"""
from __future__ import annotations

import math
import platform
from dataclasses import dataclass

import numpy as np
import scipy
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad, solve_ivp

PI = np.pi
EPSILONS = (0.01, 0.005, 0.0025, 0.00125)
TARGET = np.array([-1.0, 0.0, 0.0], dtype=complex)
SIGNS = (+1, -1)
NODES, WEIGHTS = leggauss(96)
NODES = (NODES + 1.0) / 2.0
WEIGHTS = WEIGHTS / 2.0
# Centered coordinates make endpoint and quadratic-integral evaluations
# much better conditioned than monomials in t.
X = Polynomial([0.5, 0.5], domain=[0.0, 1.0])
Q = X**3 * (1.0 - X)**3
P = Q * (1.0 - 2.0 * X)


def require(condition: bool, message: str) -> None:
    """Keep validation active under python -O."""
    if not condition:
        raise RuntimeError(message)


def integrate(f):
    """Deterministic high-order Gauss-Legendre quadrature on [0, 1]."""
    return float(sum(w * f(t) for t, w in zip(NODES, WEIGHTS)))


def complex_quad(f):
    """Independent adaptive integration for the Fourier closure."""
    real = quad(lambda t: float(np.real(f(t))), 0, 1, epsabs=2e-12)[0]
    imag = quad(lambda t: float(np.imag(f(t))), 0, 1, epsabs=2e-12)[0]
    return real + 1j * imag


def base_polynomial(delta):
    return (delta / 2.0) * X**2 * (1.0 - X)**2 * (1.0 - 2.0 * X)


def quadratic_form(y, delta):
    yp = y.deriv()
    return integrate(lambda t: (delta**2 * y(t)**2 - yp(t)**2) / delta)


def cross_constraint(y, q, delta):
    y2, q2 = y.deriv(2), q.deriv(2)
    return integrate(
        lambda t: (
            q(t) * (y2(t) + delta**2 * y(t))
            + y(t) * (q2(t) + delta**2 * q(t))
        ) * (np.cos(PI*t) / np.sin(PI*t)) / delta
    )


@dataclass
class Pulse:
    delta: float
    y: Polynomial
    trim: bool

    def __post_init__(self):
        self.yp = self.y.deriv()
        self.h = (self.y.deriv(2) + self.delta**2 * self.y) / self.delta
        self.s = quadratic_form(self.y, self.delta)
        # Endpoint Taylor coefficients with the constant term omitted:
        # this evaluates h(t)-h(0) or h(t)-h(1) without cancellation.
        self.start_coeff = np.array([
            self.h.deriv(k)(0) / math.factorial(k)
            for k in range(1, self.h.degree() + 1)
        ])
        self.end_coeff = np.array([
            self.h.deriv(k)(1) / math.factorial(k)
            for k in range(1, self.h.degree() + 1)
        ])
        self.a = -integrate(lambda t: self.j(t) * self.yp(t) / self.delta)
        self.k = integrate(lambda t: self.j(t) * self.y(t))
        self.eta = -self.a if self.trim else 0.0

    def w(self, t):
        # The quotient w = (h-cos(pi*t))/sin(pi*t) has removable
        # endpoint singularities.  Divide the Taylor expansion by t or
        # by 1-t first, using sinc for a stable denominator.
        if t <= 0.5:
            a = np.polynomial.polynomial.polyval(t, self.start_coeff)
            b = 0.5 * PI**2 * t * np.sinc(t/2.0)**2
            return (a + b) / (PI * np.sinc(t))
        r = 1.0 - t
        a = -np.polynomial.polynomial.polyval(-r, self.end_coeff)
        b = 0.5 * PI**2 * r * np.sinc(r/2.0)**2
        return (a - b) / (PI * np.sinc(r))

    def j(self, t):
        # Equivalent to (h*cos(theta)-1)/sin(theta), including endpoints.
        return self.w(t) * np.cos(PI*t) - np.sin(PI*t)

    def aux_coefficient(self, sign):
        return 1j * (self.a + self.eta) - sign * self.k


def make_pulse(delta, mode):
    y0 = base_polynomial(delta)
    if mode == "closure":
        return Pulse(delta, y0, trim=False)
    sq = quadratic_form(Q, delta)
    require(sq > 0.0, "example must have positive symmetric trial form")
    if mode == "phase":
        yo = y0
    elif mode == "full":
        target = integrate(lambda t: Q(t) / np.sin(PI*t))
        lp = cross_constraint(P, Q, delta)
        require(abs(lp) > 1e-6, "full-return trial cross coefficient is singular")
        yo = y0 + ((target - cross_constraint(y0, Q, delta))/lp) * P
    else:
        raise ValueError(mode)
    so = quadratic_form(yo, delta)
    require(so < 0.0, "example must have negative antisymmetric trial form")
    return Pulse(delta, yo + np.sqrt(-so / sq) * Q, trim=(mode == "full"))


def evolution(epsilon, pulse, sign):
    g = PI + epsilon**2 * pulse.eta

    def rhs(t, psi):
        u = 1j * pulse.w(t)
        hmat = np.array([
            [0.0, g, epsilon],
            [g, 0.0, epsilon * u.conjugate()],
            [epsilon, epsilon * u, sign * pulse.delta],
        ], dtype=complex)
        return -1j * hmat @ psi

    solution = solve_ivp(
        rhs, (0.0, 1.0), np.array([1.0, 0.0, 0.0], dtype=complex),
        method="DOP853", rtol=2e-12, atol=1e-14, max_step=1.0/300.0,
    )
    require(solution.success, f"Schrödinger solver failed: {solution.message}")
    result = solution.y[:, -1]
    require(abs(np.linalg.norm(result) - 1.0) < 2e-10, "unit norm failed")
    return result


def test_example(name, pulse):
    d = pulse.delta
    y, yp, h = pulse.y, pulse.yp, pulse.h
    require(max(abs(y(0)), abs(y(1)), abs(yp(0)), abs(yp(1))) < 1e-10,
            "the oscillator endpoints are not clamped")
    require(abs(h(0)-1.0) < 2e-10 and abs(h(1)+1.0) < 2e-10,
            "wrong endpoint forcing values")
    closure = {s: complex_quad(lambda t: h(t)*np.exp(1j*s*d*t)) for s in SIGNS}
    require(max(map(abs, closure.values())) < 2e-10, "Fourier closure coefficient")
    q_direct = quad(lambda t: h(t)*y(t), 0.0, 1.0, epsabs=5e-11)[0]
    require(abs(q_direct-pulse.s) < 2e-9, "inconsistent quadratic forms")
    if name == "below threshold":
        require(pulse.s < -1e-3, "expected negative signed phase coefficient")
    else:
        require(abs(pulse.s) < 2e-9, "expected zero signed phase coefficient")
    if name == "phase-only":
        require(abs(pulse.k) > 1e-2, "the phase-only example must retain auxiliary error")
    if name == "full return":
        require(abs(pulse.k) < 2e-9, "auxiliary branch constraint")
        require(abs(pulse.a) > 1.0, "the full construction must have a nontrivial trim")
    peak_sample = max(abs(pulse.w(float(t))) for t in np.linspace(0, 1, 2001))
    print(f"\n{name}: delta*T={d:.8f}; S={pulse.s:.10g}; K={pulse.k:.10g}; "
          f"common trim={pulse.eta:.8g}; sampled peak |u|={peak_sample:.6g}")
    print(f"  F(+)= {closure[1]:.3g}; F(-)= {closure[-1]:.3g}")
    print("  epsilon | max leak/e^3 | rel phase/e^2 | rel phase/e^4 | "
          "max aux/e^2 | max aux/e^4 | max norm error/e^3 | max return phase/e^4")

    rows = []
    for epsilon in EPSILONS:
        states = {s: evolution(epsilon, pulse, s) for s in SIGNS}
        plus, minus = states[1], states[-1]
        relative_phase = float(np.angle(plus[0] / minus[0]))
        leakage = max(abs(z[2]) for z in states.values())
        auxiliary = max(abs(z[1]) for z in states.values())
        norm_error = max(np.linalg.norm(z - TARGET) for z in states.values())
        return_phase = max(abs(np.angle(-z[0])) for z in states.values())
        rows.append((epsilon, leakage, relative_phase, auxiliary, norm_error, return_phase))
        print(f"  {epsilon:.5f} | {leakage/epsilon**3: .7g} | "
              f"{relative_phase/epsilon**2: .7g} | {relative_phase/epsilon**4: .7g} | "
              f"{auxiliary/epsilon**2: .7g} | {auxiliary/epsilon**4: .7g} | "
              f"{norm_error/epsilon**3: .7g} | {return_phase/epsilon**4: .7g}")
        # Check the retained auxiliary coefficient in *both* sectors.
        if name != "full return":
            for s in SIGNS:
                expected = pulse.aux_coefficient(s)
                require(abs(states[s][1]/epsilon**2 - expected) < 1e-4,
                        f"auxiliary coefficient mismatch in sector {s:+}")
        if name == "below threshold":
            require(abs(relative_phase/epsilon**2 - 2.0*pulse.s) < 2e-6,
                    "relative phase does not agree with the nonzero second-order term")

    def scaled(index, power):
        return np.array([abs(row[index])/row[0]**power for row in rows])

    # Robust finite checks: all rescaled errors are bounded; nonzero examples
    # have stable coefficients.  Deliberately do not infer universal
    # asymptotics from a short sequence of floating-point values.
    leak3 = scaled(1, 3)
    require(max(leak3) < 1.2*min(leak3), "leakage cubic scaling check")
    if name == "phase-only":
        require(max(scaled(2, 4)) < 0.1, "phase-only fourth-order phase magnitude")
        require(max(scaled(2, 4)) < 1.3*min(scaled(2, 4)),
                "phase-only fourth-order phase scaling check")
        require(min(scaled(3, 2)) > 0.02, "auxiliary coefficient must survive")
        require(max(scaled(3, 2)) < 1.2*min(scaled(3, 2)),
                "auxiliary quadratic scaling check")
    if name == "full return":
        require(max(scaled(2, 4)) < 40.0, "relative phase fourth-order magnitude")
        require(max(scaled(2, 4)) < 1.2*min(scaled(2, 4)),
                "relative phase fourth-order scaling check")
        require(max(scaled(5, 4)) < 30.0, "individual return phases fourth-order magnitude")
        require(max(scaled(5, 4)) < 1.2*min(scaled(5, 4)),
                "individual return phases fourth-order scaling check")
        require(max(scaled(3, 4)) < 400.0, "auxiliary fourth-order magnitude")
        require(max(scaled(3, 4)) < 1.2*min(scaled(3, 4)),
                "auxiliary fourth-order scaling check")
        require(max(scaled(4, 3)) < 100.0, "full-column cubic magnitude")
        require(max(scaled(4, 3)) < 1.2*min(scaled(4, 3)),
                "full-column cubic scaling check")


def main():
    print(f"Python {platform.python_version()}; NumPy {np.__version__}; SciPy {scipy.__version__}")
    print("Fixed T=1 examples, two inaccessible detuning sectors per simulation.")
    test_example("below threshold", make_pulse(0.8 * PI, "closure"))
    test_example("phase-only", make_pulse(1.5 * PI, "phase"))
    test_example("full return", make_pulse(1.5 * PI, "full"))
    print("\nPASS: finite coefficient and evolution checks (not a proof of the theorem).")


if __name__ == "__main__":
    main()
