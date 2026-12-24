"""Check the bounded-port transfer law or solve it for a given L = kappa*t0.

    python3 tests/transfer.py
    python3 tests/transfer.py 1

The pulse formulas use kappa = 1. The ODE starts with unit source amplitude.
Requires NumPy and SciPy. The inverse calculation uses binary64 for 0 < L <= 700.
The sampled constraints and numerical residuals test the formulas. The proof
of optimality is in the science notes.
"""

import argparse
from dataclasses import dataclass
from math import exp, expm1, isfinite, log, log1p, sqrt

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq


THRESHOLD = log(2.0)
SWITCH = brentq(lambda d: 1 - 2*d - 2*d*d - d**3/2, 0, 0.5, xtol=1e-15)
TOL = 1e-10


@dataclass(frozen=True)
class Pulse:
    d: float
    c: float
    r: float
    R: float

    @property
    def L(self):
        return self.d + log1p(self.R) - log(2*self.R)

    def edge(self, u):
        """Return positive coupling magnitudes and the unnormalized echo field.

        Local time u runs from 0 to 2d. The receiver clock is delayed by L.
        Its signed coupling is negative. Internally A(d) = 1.
        """
        d, c, r = self.d, self.c, self.r
        t = abs(u - d)
        a = exp(-t/2)
        if t <= c:
            h = (1 - r - t)*a
            v = a*((c - t)*(1 - r - (c + t)/2) + expm1(d - c)/(2 + c))
            y = (r + t)**2 * a*a
        else:
            h = exp(t/2 - c)/(2 + c)
            v = a*exp(t - c)*expm1(d - t)/(2 + c)
            y = exp(-c)*(1 + (r + c)**2 - expm1(t - c)/(2 + c)**2) - a*a
        if u < d:
            # The return energy integral follows from y' = a^2 - h^2.
            J = r*r - expm1(-t) - y
            A = 1 + r*r + J - v*v
            return (h + v)/sqrt(A), 1.0, h
        beta = 1.0 if t <= c else (a - h)/sqrt(y)
        return 1.0, beta, h

    def norm(self):
        # Integrate the return power to recover the initial source energy.
        integral = quad(lambda t: self.edge(self.d + t)[2]**2,
                        0, self.d, points=[self.c], epsabs=1e-14)[0]
        return sqrt(1 + self.r**2 + integral)


def pulse(d):
    """Build the speed-optimal pulse at a prescribed half-width."""
    if not 0 < d <= THRESHOLD:
        raise ValueError("d must lie in (0, log(2)]")
    if d <= SWITCH:
        r = (d - d*d/2)/(1 + d)
        return Pulse(d, d, r, (r + d)**2)

    def matching(c):
        return c + log(2 - 2*c - 2*c*c - c**3/2) - d

    c = brentq(matching, 0, SWITCH, xtol=1e-15)
    r = (1 - c - c*c)/(2 + c)
    E = exp(d - c)
    return Pulse(d, c, r, E - 1 + E*c*(4 + c)/(2*(2 + c)))


def optimum(L):
    """Return None when transfer through five flights is impossible."""
    if not isfinite(L) or L <= 0:
        raise ValueError("L must be positive and finite")
    if L < THRESHOLD:
        return None
    if L > 700:
        raise ValueError("This binary64 calculation supports L up to 700")
    # The small positive lower endpoint keeps log(R) finite for large L.
    d = brentq(lambda x: pulse(x).L - L, exp(-L/2)/4, THRESHOLD,
               xtol=5e-324, maxiter=1000)
    return pulse(d)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def certificate(p):
    """Check the dual sign and bound, including both ends of the switch."""
    d, c, r = p.d, p.c, p.r
    lam_c = r*exp(c)*(1 + c)/(r + c)
    for t in np.linspace(0, d, 151):
        h = p.edge(d + t)[2]
        lam = r*exp(t)*(1 + t)/(r + t) if t <= c else lam_c
        eta = lam - r*exp(t/2)/h
        require(eta >= -TOL, "negative dual multiplier")
        if c < d and t >= c:
            require(abs(eta) < TOL, "nonzero multiplier on the free arc")
    # Integrate W(t) exp(-t) for A(d) = 1 and compare with lambda(d) y(d).
    bound = r*(2*c + c*c/2) + lam_c*(exp(-c) - exp(-d))
    return abs(bound - lam_c*p.R*exp(-d))


def propagate(p):
    """Integrate both port equations in flight order, reusing the actual echo."""
    d, c, L = p.d, p.c, p.L
    norm = p.norm()
    cuts = sorted(set([0.0, d - c, d, d + c, 2*d]))
    peak = 0.0
    error = 0.0

    def compare(*residuals):
        nonlocal error
        error = max(error, *(abs(x) for x in residuals))

    def run(state, points, controls, incident, expected):
        # At the source, incident + alpha*a leaves toward the receiver.
        # The receiver sees this field one transit later and returns g.
        def rhs(u, z):
            a, b = z
            alpha, beta = controls(u)
            h = incident(u)
            f = h + alpha*a
            return -alpha*(h + alpha*a/2), beta*(f - beta*b/2)

        pieces = []
        for left, right in zip(points, points[1:]):
            sol = solve_ivp(rhs, (left, right), state, method="DOP853",
                            rtol=3e-13, atol=1e-15, dense_output=True,
                            max_step=min((right - left)/10, 0.2))
            require(sol.success, sol.message)
            pieces.append((right, sol.sol))
            state = sol.y[:, -1]

        def outgoing(u):
            a, b = next(fn for right, fn in pieces if u <= right)(u)
            alpha, beta = controls(u)
            return incident(u) + alpha*a - beta*b

        nonlocal peak
        for u in np.linspace(points[0], points[-1], 161):
            alpha, beta = controls(u)
            peak = max(peak, abs(alpha), abs(beta))
            compare(outgoing(u) - expected(u))
        return state, outgoing

    def zero(_):
        return 0.0

    state, echo = run((1.0, 0.0), cuts, lambda u: p.edge(u)[:2], zero,
                      lambda u: p.edge(u)[2]/norm)
    a = exp(-d/2)/norm
    b = sqrt(p.R)*a
    compare(state[0] - a, state[1] - b)

    # The quiet interval expands the receiver population to the midpoint,
    # then empties the source by the reverse schedule.
    span = L - d
    if span > 0:
        def ramp(t):
            return exp(-t/2)/sqrt(2 - exp(-t))

        state, _ = run(state, [0, span], lambda u: (ramp(span - u), 1), zero, zero)
        midpoint = sqrt((a*a + b*b)/2)
        compare(state[0] - midpoint, state[1] - midpoint)
        state, _ = run(state, [0, span], lambda u: (1, ramp(u)), zero, zero)
    compare(state[0] - b, state[1] - a)

    def reversed_ports(u):
        alpha, beta, _ = p.edge(2*d - u)
        return beta, alpha

    state, _ = run(state, cuts, reversed_ports, echo, zero)
    compare(state[0], state[1] - 1)
    require(peak <= 1 + 1e-11, "port amplitude exceeds its cap")
    return peak, error


def regression():
    require(optimum(np.nextafter(THRESHOLD, 0)) is None, "weak-rate threshold")
    tip = optimum(THRESHOLD)
    require((tip.d, tip.c, tip.r, tip.R) == (THRESHOLD, 0, 0.5, 1), "threshold pulse")
    require(abs(pulse(SWITCH).L - 1.0555844274548045) < TOL, "switch point")
    grid = [pulse(d) for d in np.linspace(0.001, THRESHOLD, 401)]
    require(all(u.L > v.L for u, v in zip(grid, grid[1:])), "monotonicity")
    print("        d             L             c             R       peak     max error")
    for d in (0.001, 0.1, SWITCH, 0.5, 0.67, THRESHOLD):
        p = pulse(d)
        peak, residual = propagate(p)
        error = max(residual, certificate(p), abs(optimum(p.L).d - d))
        print(f"{d:10.7f}  {p.L:12.8f}  {p.c:12.8f}  {p.R:12.8f}  {peak:9.6f}  {error:10.2e}")
        require(error < TOL, "transfer or certificate residual")
    D = exp(-10)/sqrt(2)
    require(abs(2*optimum(20).d - D - 5*D*D/8) < 2*D**3, "large-L expansion")
    print("All checks passed.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("L", nargs="?", type=float, help="dimensionless peak rate kappa*t0")
    args = parser.parse_args()
    if args.L is None:
        regression()
        return
    L = args.L
    try:
        p = optimum(L)
    except ValueError as exc:
        parser.error(str(exc))
    if p is None:
        print("Exact transfer is impossible through 5 t0. Later times are unresolved.")
        return
    if 2*p.d/L < 1e-13:
        print(f"T_min/t0 = 3 + {2*p.d/L:.15g}    kappa*T_min = 3*L + {2*p.d:.15g}")
    else:
        print(f"T_min/t0 = {3 + 2*p.d/L:.15g}    kappa*T_min = {3*L + 2*p.d:.15g}")
    print(f"kappa*(T_min - 3*t0) = {2*p.d:.15g}")
    print(f"d = {p.d:.15g}    c = {p.c:.15g}    r = {p.r:.15g}    R = {p.R:.15g}")
    print(f"State and field amplitude factor for unit input = {1/p.norm():.15g}")


if __name__ == "__main__":
    main()
