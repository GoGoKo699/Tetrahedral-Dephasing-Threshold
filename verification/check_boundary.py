"""Finite checks of the boundary phase convention and the four bath signals."""

from cmath import exp
from itertools import product
from math import isfinite, pi, sqrt


TOL = 2e-12
S = sqrt(3)
LABELS = range(4)


def close(actual, expected):
    error = abs(actual - expected)
    if not isfinite(error) or error > TOL:
        raise AssertionError(f"{actual!r} != {expected!r}")


def inner(x, y):
    return sum(a.conjugate() * b for a, b in zip(x, y))


def combine(columns, weights):
    return tuple(sum(x * w for x, w in zip(row, weights))
                 for row in zip(*columns))


def check_frame(t):
    c = [[inner(u, v) for v in t] for u in t]
    z = [[a / abs(a) for a in row] for row in c]
    # The square root of B has one eigenvalue on the constant vector
    # and one on its orthogonal complement.
    small, large = sqrt(1 - S / 2), sqrt(1 + 3 * S / 2)
    b = [tuple(small * (i == j) + (large - small) / 4 for i in LABELS)
         for j in LABELS]
    markers = [tuple(x * y for x in u for y in v) for u, v in zip(t, b)]
    inverse = [[z[i][j] - 2 * (i == j) for j in LABELS] for i in LABELS]
    signals = [combine(markers, col) for col in zip(*inverse)]
    gram = [[inner(u, v) for v in markers] for u in markers]

    for i, j in product(LABELS, repeat=2):
        close(inner(b[i], b[j]), 1 if i == j else S / 2)
        close(gram[i][j], (1 - S / 2) * (i == j) + S * c[i][j] / 2)
        clipped = S * c[i][j] / max(1, abs(S * c[i][j]))
        close(clipped, z[i][j])
        close(inner(signals[i], signals[j]), int(i == j))
        # The Schur multiplier on |i><j| uses the transposed marker Gram.
        close(sum(row[i] * row[j].conjugate() for row in z) / 4, gram[j][i])
    for j, col in enumerate(zip(*z)):
        rebuilt = combine(signals, [x / 2 for x in col])
        for actual, expected in zip(rebuilt, markers[j]):
            close(actual, expected)
        spinor = combine(t, col)
        close(inner(spinor, spinor), (1 + S)**2)

    for k, signal in enumerate(signals):
        amplitudes = [inner(signal, marker) for marker in markers]
        for j in LABELS:
            close(amplitudes[j], z[k][j] / 2)
            close(amplitudes[j] * z[k][j].conjugate(), 1 / 2)
        # Recover the unique weights from (Z/2)^(-1) G (Z/2)^(-1).
        for l in LABELS:
            entry = sum(inverse[k][i] * gram[i][j] * inverse[j][l]
                        for i, j in product(LABELS, repeat=2))
            close(entry / 4, (k == l) / 4)

    score = sum(c[i][j] * gram[j][i] for i, j in product(LABELS, repeat=2))
    close(score, (1 + S)**2)
    for rest in product((1, -1, 1j, -1j), repeat=3):
        spinor = combine(t, (1, *rest))
        if inner(spinor, spinor).real > (1 + S)**2 + TOL:
            raise AssertionError("A sampled phase exceeded the score bound")
    return z


def check_boundary():
    omega = exp(2j * pi / 3)
    t = [(1, 0)] + [(1 / S, sqrt(2 / 3) * omega**j) for j in range(3)]
    z = check_frame(t)
    # Rephasing the four rays changes the correction rows covariantly.
    order = (2, 0, 3, 1)
    phase = [exp(1j * x) for x in (0.17, -0.45, 1.2, 2.7)]
    changed = [tuple(phase[i] * x for x in t[order[i]]) for i in LABELS]
    other = check_frame(changed)
    for i, j in product(LABELS, repeat=2):
        close(other[i][j], phase[i].conjugate() * phase[j] * z[order[i]][order[j]])

    a = 1 / S
    probes = t + [(0, 1), (1j / sqrt(2), 1 / sqrt(2))]
    for u in probes:
        x = [abs(inner(v, u))**2 for v in t]
        close(sum(x), 2)
        close(sum(v**2 for v in x), 4 / 3)
        total = 0
        for v in x:
            y = sqrt(v)
            q = (a*a*(1 + 2*a) + (1 + 2*a + 3*a*a)*v - v*v) / (2*a*(1 + a)**2)
            close(q - y, (1-y) * (y-a)**2 * (y+1+2*a) / (2*a*(1+a)**2))
            total += q
        close(total, 1 + S)


if __name__ == "__main__":
    check_boundary()
    print("PASS boundary phases, unique weights and four-signal readout")
