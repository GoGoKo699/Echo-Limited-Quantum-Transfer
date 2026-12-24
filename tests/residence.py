"""Check the residence frontier in science/residence.md (requires SciPy).

    python3 tests/residence.py
    python3 tests/residence.py 0.55 4
    python3 tests/residence.py --deadline 1 5

Positional arguments are the dimensionless half-width d and penalty alpha.
The calculation uses A(2d) = 1 internally and reports unit-input quantities.
The numerical checks sample constraints and integrate the dual bound. Exact
optimality and the range of the formulas are addressed in the science notes.
"""

import argparse
from dataclasses import dataclass
from math import exp, expm1, isfinite, log, log1p, sqrt
from random import Random

from scipy.integrate import quad
from scipy.optimize import brentq


THRESHOLD = log(2.0)
SWITCH = brentq(lambda d: 1 - 2*d - 2*d*d - d**3/2, 0, 0.5, xtol=1e-15)
TOL = 1e-10


def first_crossing(test, left, right):
    """First nonnegative point for a strictly increasing test, clipped at right."""
    if test(left) >= 0:
        return left
    if test(right) <= 0:
        return right
    return brentq(test, left, right, xtol=1e-15)


@dataclass(frozen=True)
class Fold:
    d: float
    alpha: float
    w: float
    ell: float
    c: float
    x_ell: float

    @property
    def D(self):
        return 2 + self.alpha*self.w + self.c

    def tail(self, t):
        """Integral of Q from t to d, split at the two switches."""
        total = 0.0
        if t < self.ell:
            u = self.ell - t
            total += (u + exp(t)*expm1(u))/self.alpha
            t = self.ell
        if t < self.c:
            u = self.c - t
            total += u*(1 - self.x_ell - (t - self.ell) - u/2)
            t = self.c
        return total + exp(t - self.c)*expm1(self.d - t)/self.D

    def fields(self, t):
        """Return b, h, f and lambda. At d use the last nonempty piece."""
        a0 = exp(self.d/2)
        a = a0*exp(-t/2)
        gamma = self.alpha/a0
        if t < self.ell or self.ell == self.d:
            b = a*exp(t)*(self.w + (t - expm1(-t))/self.alpha)
            h = a*(1 + exp(t))/self.alpha
            return b, h, b + h, exp(-t/2)/b
        # Use a difference from the first switch. Directly subtracting
        # gamma from a nearly equal term loses the small terminal weight.
        delta = min(t, self.c) - self.ell
        x = self.x_ell + delta
        if self.ell > 0:
            C = 1 + self.alpha*self.w + self.ell
            diff = expm1(delta)*(C + delta) + delta*(1 - C/self.x_ell)
            lam = (1/self.x_ell + exp(self.ell)*diff/x)/a0
        else:
            lam = exp(min(t, self.c))*(1 + self.alpha*self.w + min(t, self.c))/(a0*x) - gamma
        if t <= self.c:
            return a*x, a*(1 - x), a, lam
        # Integrate (b^2)' = a^2 - h^2 exactly on III.
        u = t - self.c
        xc = self.x_ell + (self.c - self.ell)
        y = exp(self.d - self.c)*(xc**2 - expm1(-u) - expm1(u)/self.D**2)
        return sqrt(y), a*exp(u)/self.D, a, lam

    def weights(self, t):
        b, h, _, lam = self.fields(t)
        # On I the sender constraint is slack. On III the receiver
        # constraint is slack. Use exact zeros to avoid cancellation.
        if t < self.ell or self.ell == self.d:
            return lam*(1 + b/h), 0.0
        if t > self.c:
            return 0.0, lam
        a0 = exp(self.d/2)
        x = self.x_ell + (t - self.ell)
        factor = 2 + self.alpha*self.w + t
        eta = exp(t)*((1-x)*factor - 1)/(a0*x*(1-x))
        return eta, (exp(t)*factor - self.alpha)/a0

    def integral(self, func):
        return quad(func, 0, self.d, points=[self.ell, self.c],
                    epsabs=2e-13, epsrel=2e-13)[0]


def make_fold(d, alpha, w):
    if alpha == 0:
        ell = 0.0
    else:
        ell = first_crossing(lambda t: exp(t)*(w + (t + 2)/alpha) - 1, 0, d)
    x_ell = w if ell == 0 else exp(ell)*(w + (ell - expm1(-ell))/alpha)

    def release(t):
        return 1 - (1 - x_ell - (t - ell))*(2 + alpha*w + t)

    c = first_crossing(release, ell, d)
    return Fold(d, alpha, w, ell, c, x_ell)


def solve_fold(d, alpha):
    if not (isfinite(d) and isfinite(alpha) and d > 0 and alpha >= 0):
        raise ValueError("Use finite d > 0 and alpha >= 0")

    def matching(w):
        return make_fold(d, alpha, w).tail(0) - w

    if matching(0.5) > 1e-14:
        raise ValueError("No bracket in [0, 1/2] for this pair. Try a larger alpha.")
    w = 0.5 if matching(0.5) >= 0 else brentq(matching, 0, 0.5, xtol=1e-25)
    return make_fold(d, alpha, w)


@dataclass(frozen=True)
class Result:
    L: float
    R: float
    H: float
    residual: float


def verify(p):
    """Test the folded populations, both sides of the rate caps and the dual."""
    d = p.d
    R = p.fields(d)[0]**2
    if R > 1 + TOL:
        raise ValueError("The ratio exceeds one. Try a larger alpha.")
    if d > THRESHOLD and p.c < d and exp(d - p.c) > p.D + TOL:
        raise ValueError("The return amplitude exceeds its envelope on III.")
    L = max(d, d + log1p(R) - log(2*R))
    J = p.integral(lambda t: p.fields(t)[1]**2)
    H = 2*J/(1 + R + 2*J)
    bound = p.integral(lambda t: p.weights(t)[1]*exp(d-t))
    terminal = p.fields(d)[3]*R - p.alpha*exp(-d/2)*J

    def early(t):
        v = exp((d-t)/2)*p.tail(t)
        return v + p.fields(t)[1]

    def source(t):
        if t >= p.ell:
            return exp(d-t)
        energy = quad(lambda s: p.fields(s)[2]**2, t, p.ell)[0]
        return exp(d-p.ell) + energy

    # Check the populations by direct integration of both power balances.
    gain = p.integral(lambda t: p.fields(t)[2]**2 - p.fields(t)[1]**2)
    early_energy = p.integral(lambda t: early(t)**2)
    error = max(abs(p.tail(0) - p.w), abs(bound - terminal)/max(1, abs(terminal), abs(p.alpha*exp(-d/2)*J)),
                abs(gain + p.fields(0)[0]**2 - R),
                abs(source(0) + early_energy - (1 + R + 2*J))/(1+R+2*J),
                abs(2*R*exp(L - d) - (1 + R)))
    if p.ell == d:
        W = expm1(2*d)/2 + d*exp(d)
        C = exp(d - L)/2
        error = max(error, abs(H - C/(W + C)))
    # Sample each active interval individually to catch short segments.
    for left, right in zip((0, p.ell, p.c), (p.ell, p.c, d)):
        if left == right:
            continue
        for i in range(33):
            t = min(right, left + (right - left)*i/32)
            b, h, f, _ = p.fields(t)
            eta, F = p.weights(t)
            # Scale slackness tests by the largest local term, with
            # a unit floor, as the folded multipliers can be large.
            scale = max(1, abs(eta), abs(F), p.alpha*exp(-d/2))
            error = max(error, (f*f - source(t))/source(t), abs(f-h) - b,
                        early(t)**2/source(0) - 1, -eta/scale, -F/scale,
                        abs(F*(exp(d-t) - f*f))/(scale*exp(d-t)),
                        abs(eta*(f-h-b))/(scale*max(f, h, b, 1)))
    if not isfinite(error) or error >= TOL:
        raise AssertionError(f"Residual {error:.3g} for {p}")
    return Result(L, R, H, error)


def at_deadline(L, flights):
    """Solve the two nested scalar equations. Moderate binary64 parameter range."""
    if not (THRESHOLD <= L <= 10 and 3 < flights <= 5):
        raise ValueError("Use log(2) <= L <= 10 and 3 < T/t0 <= 5 for this numerical inversion.")
    d = L*(flights - 3)/2
    target = exp(d-L)/(2 - exp(d-L))
    lo = 0.0
    if d > THRESHOLD:
        # At the lower bracket the join is at w = 1/2. Choose the
        # nonpositive side in case the numerical switch lands just outside.
        negative = 4*d*exp(d)
        for _ in range(70):
            test = (lo + negative)/2
            if make_fold(d, test, 0.5).tail(0) > 0.5:
                lo = test
            else:
                negative = test
        lo = negative

    def difference(alpha):
        return solve_fold(d, alpha).fields(d)[0]**2 - target

    gap = difference(lo)
    if gap < -2e-12*target:
        raise ValueError("Deadline earlier than the minimum. Check tests/transfer.py.")
    if abs(gap) <= 2e-12*target:
        penalty = lo
    else:
        hi = max(1.0, 2*lo)
        while difference(hi) > 0:
            hi *= 2
        penalty = brentq(difference, lo, hi, xtol=1e-14)
    fold = solve_fold(d, penalty)
    if abs(verify(fold).L - L) > TOL:
        raise ArithmeticError("Insufficient accuracy in deadline inversion.")
    return fold


def regression():
    rng = Random(4)
    widths = [0.001, 0.1, SWITCH, 0.42, 0.55, 0.65, THRESHOLD]
    widths += [rng.uniform(0.0001, THRESHOLD) for _ in range(10)]
    short = []
    for d in widths:
        penalties = [0, 0.1, 0.5, 1, 2, 2.5, 3, 3.5, 4, 5, 7, 10, 15, 20]
        penalties += [rng.uniform(0.1, 10) for _ in range(15)]
        short.extend((d, alpha) for alpha in penalties)
    long = [(0.7, 1), (0.78, 6), (0.8, 6), (0.9, 8), (1, 11),
            (1.25, 20), (1.3, 25), (1.5, 40), (2, 100), (3, 750)]
    for label, pairs in [("d <= log(2)", short), ("d > log(2)", long)]:
        worst = max(verify(solve_fold(d, a)).residual for d, a in pairs)
        print(f"{label}    {len(pairs)} cases    largest residual {worst:.3g}")
    tip = verify(solve_fold(THRESHOLD, 0))
    if abs(tip.H - 1/3) > TOL or abs(tip.L - THRESHOLD) > TOL:
        raise AssertionError("Five-transit endpoint")
    for L, flights, expected in [(THRESHOLD, 5, 1/3), (1, 5, 0.084363708498),
                                 (2, 5, 0.011990818998), (1, 4, None), (5, 3.2, None)]:
        result = verify(at_deadline(L, flights))
        if expected is not None and abs(result.H - expected) > TOL:
            raise AssertionError("Deadline inversion")
    print("All residence checks passed.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("d", nargs="?", type=float, help="half the scaled delay beyond three flights")
    parser.add_argument("alpha", nargs="?", type=float, help="nonnegative return penalty")
    parser.add_argument("--deadline", type=float, nargs=2, metavar=("L", "FLIGHTS"),
                        help="compute the optimum at a specified L and T/t0")
    args = parser.parse_args()
    if args.d is None and args.deadline is None:
        regression()
        return
    if args.deadline and args.d is not None:
        parser.error("Specify a deadline or a pulse, not both.")
    if not args.deadline and args.alpha is None:
        parser.error("Supply both d and alpha, or neither to run the checks.")
    try:
        p = at_deadline(*args.deadline) if args.deadline else solve_fold(args.d, args.alpha)
        result = verify(p)
    except (ValueError, ArithmeticError) as exc:
        parser.error(str(exc))
    L, H = result.L, result.H
    print(f"d = {p.d:.12g}    alpha = {p.alpha:.12g}    w = {p.w:.12g}")
    print(f"Switches    ell = {p.ell:.12g}    c = {p.c:.12g}")
    print(f"L = {L:.12g}    kappa*T = {3*L + 2*p.d:.12g}    T/t0 = {3 + 2*p.d/L:.12g}")
    print(f"R = {result.R:.12g}    H = {H:.12g}    A_ch/t0 = {1 + 2*H:.12g}")
    print(f"Largest residual = {result.residual:.3g}")


if __name__ == "__main__":
    main()
