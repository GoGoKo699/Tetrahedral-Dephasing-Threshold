"""Deterministic finite checks for the four-path dephasing formulas."""

from cmath import exp, phase
from itertools import product
from math import acos, asin, atan2, cos, isfinite, pi, sin, sqrt
from random import Random

from check_boundary import check_boundary


I = ((1, 0), (0, 1))
X = ((0, 1), (1, 0))
Y = ((0, -1j), (1j, 0))
Z = ((1, 0), (0, -1))
TOL = 2e-12


def scaled(c, m):
    return tuple(tuple(c * x for x in row) for row in m)


def adjoint(m):
    return tuple(tuple(x.conjugate() for x in col) for col in zip(*m))


def multiply(m, n):
    return tuple(tuple(sum(a * b for a, b in zip(row, col))
                       for col in zip(*n)) for row in m)


def tensor(m, n):
    return tuple(tuple(x * y for x in row for y in subrow)
                 for row in m for subrow in n)


def trace(m):
    return sum(row[i] for i, row in enumerate(m))


def flat_expectation(m, flat):
    return sum(flat[i].conjugate() * m[i][j] * flat[j]
               for i in range(4) for j in range(4)).real / 4


def close(value, expected):
    if not isfinite(abs(value - expected)) or abs(value - expected) > TOL:
        raise AssertionError(f"{value!r} != {expected!r}")


def matrix_close(a, b):
    for row, reference in zip(a, b):
        for entry, expected in zip(row, reference):
            close(entry, expected)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def minus(a, b):
    return tuple(x - y for x, y in zip(a, b))


def cross(a, b):
    x, y, z = a
    u, v, w = b
    return (y * w - z * v, z * u - x * w, x * v - y * u)


def unit(a):
    length = sqrt(dot(a, a))
    return tuple(x / length for x in a)


def density(v):
    x, y, z = v
    return (((1 + z) / 2, (x - 1j * y) / 2),
            ((x + 1j * y) / 2, (1 - z) / 2))


def spinor(v):
    x, y, z = v
    if z < 0:
        bottom = sqrt((1 - z) / 2)
        return ((x - 1j * y) / (2 * bottom), bottom)
    top = sqrt((1 + z) / 2)
    return (top, (x + 1j * y) / (2 * top))


def inner(a, b):
    return sum(x.conjugate() * y for x, y in zip(a, b))


AXES = (tensor(Y, I), tensor(Z, Y), tensor(X, Y))
TWIRL = (tensor(I, I), tensor(I, Y), tensor(Y, X), tensor(Y, Z))


def phase_matrix(flat):
    return tuple(tuple(x * y.conjugate() for y in flat) for x in flat)


def pauli_slice(v):
    identity = tensor(I, I)
    return tuple(tuple(identity[i][j] + sum(
        axis[i][j] * coord for axis, coord in zip(AXES, v))
        for j in range(4)) for i in range(4))


def check_slice_and_threshold():
    paths = tuple(multiply(scaled(1j, Y) if b else I, scaled(1j, X) if a else I)
                  for a, b in product(range(2), repeat=2))
    for v in ((0, 0, 0), (.23, -.31, .27), (.5, .5, .5), (0, 1, 0)):
        gram = tuple(tuple(trace(multiply(multiply(a, density(v)), adjoint(b)))
                           for b in paths) for a in paths)
        matrix_close(gram, pauli_slice(v))
    matrix = phase_matrix((1, 1j, 1j, 1j))
    images = [multiply(multiply(p, matrix), adjoint(p)) for p in TWIRL]
    average = tuple(tuple(sum(m[i][j] for m in images) / 4 for j in range(4))
                    for i in range(4))
    matrix_close(average, pauli_slice((.5, .5, .5)))
    n = (1 / sqrt(3),) * 3
    close(dot(n, (.5, .5, .5)), sqrt(3) / 2)


def support(n):
    x, y, z = n
    total = x * x + y * y
    if z * z * total <= (x * y) ** 2:
        return sqrt(total), 0
    q = total - (x * y / z) ** 2
    return (total * z * z + (x * y) ** 2) / (2 * x * y * z), q


def check_support_and_readout(rng):
    directions = [(1, 0, 0), (1, 1, 1), (1, 1, .70), (1, 1, .71)]
    directions.extend(tuple(sorted((rng.random() for _ in range(3)), reverse=True))
                      for _ in range(48))
    for n in directions:
        x, y, z = n
        h, q = support(n)
        a = sqrt(q / 2) / x
        b = sqrt(q / 2) / y if y else 0
        u, t = acos(a), asin(b)
        s = atan2(-y * cos(t), x * sin(u))
        flat = (1, exp(1j * (t - s)), exp(1j * (u - s)), exp(1j * (u + t)))
        close(dot(n, tuple(flat_expectation(axis, flat) for axis in AXES)), h)
        for _ in range(32):
            sample = (1, *(exp(2j * pi * rng.random()) for _ in range(3)))
            value = dot(n, tuple(flat_expectation(axis, sample) for axis in AXES))
            if value > h + TOL:
                raise AssertionError("Sampled phase exceeded the analytic support")
        n = unit(n)
        direct = tuple(tuple(sum(c * a[i][j] for c, a in zip(n, AXES))
                             for j in range(4)) for i in range(4))
        # Difference of the two first-qubit projectors within each Y sector.
        first = [tensor(minus_matrix(scaled(2, density((sign * n[2], n[0], sign * n[1]))), I),
                        density((0, sign, 0))) for sign in (1, -1)]
        matrix_close(direct, tuple(tuple(a + b for a, b in zip(r1, r2))
                                   for r1, r2 in zip(*first)))


def minus_matrix(a, b):
    return tuple(tuple(x - y for x, y in zip(r1, r2)) for r1, r2 in zip(a, b))


def face_data(points):
    normals, areas = [], []
    for i, opposite in enumerate(points):
        a, b, c = (p for j, p in enumerate(points) if j != i)
        normal = cross(minus(b, a), minus(c, a))
        if dot(normal, minus(opposite, a)) > 0:
            normal = tuple(-x for x in normal)
        areas.append(sqrt(dot(normal, normal)) / 2)
        normals.append(unit(normal))
    p = tuple(a / sum(areas) for a in areas)
    for i in range(3):
        close(sum(w * n[i] for w, n in zip(p, normals)), 0)
    heights = tuple(max(dot(x, n) for x in points) for n in normals)
    radius = dot(p, heights)
    if radius > 1 / 3 + TOL:
        raise AssertionError("Frame violated the inradius bound")
    return p, normals, heights, radius


def verify_sampler(points, data):
    p, normals, heights, radius = data
    frame = tuple(spinor(x) for x in points)
    recovered = [[0j] * 4 for _ in range(4)]
    for weight, n, h in zip(p, normals, heights):
        if 1 + h < TOL:
            continue
        representative = spinor(n)
        means = [sqrt(2 / (1 + h)) * inner(x, representative) for x in frame]
        for signs in product((1, -1), repeat=4):
            probability = weight * (1 + h) / (1 + radius)
            flat = []
            for mean, sign in zip(means, signs):
                probability *= (1 + sign * min(1, abs(mean))) / 2
                flat.append(sign * exp(1j * phase(mean)))
            for i, row in enumerate(recovered):
                for j in range(4):
                    row[j] += probability * flat[i] * flat[j].conjugate()
    expected = tuple(tuple(1 if i == j else inner(x, y) / (1 + radius)
                           for j, y in enumerate(frame)) for i, x in enumerate(frame))
    matrix_close(recovered, expected)


def kernel_projection(frame):
    """Return I - U(U*U)^(-1)U* with U's rows the four bras."""
    u = adjoint(tuple(zip(*frame)))
    (a, b), (c, d) = multiply(adjoint(u), u)
    inv = scaled(1 / (a * d - b * c), ((d, -b), (-c, a)))
    q = minus_matrix(tensor(I, I), multiply(multiply(u, inv), adjoint(u)))
    matrix_close(multiply(q, q), q)
    matrix_close(multiply(q, u), ((0, 0),) * 4)
    return q


def check_projector_span(gram):
    """The Gram of the four projectors has eigenvalues 2 and 2/3 (triple)."""
    for i, row in enumerate(gram):
        for j, entry in enumerate(row):
            close(abs(entry) ** 2, 1 if i == j else 1 / 3)


def check_rounding(points, data, rng, regular=False):
    _, normals, heights, radius = data
    frame = tuple(spinor(x) for x in points)
    q = kernel_projection(frame)
    gram = tuple(tuple(inner(x, y) for y in frame) for x in frame)
    if regular:
        check_projector_span(gram)
        check_projector_span(scaled(2, q))
        matrix_close(scaled(2, q), minus_matrix(scaled(2, tensor(I, I)), gram))
    # Test both a rank-one slack and a generally rank-two slack.
    slacks = [scaled(.5, q)]
    for rank in (1, 2):
        m = tuple(tuple(complex(rng.gauss(0, 1), rng.gauss(0, 1))
                        for _ in range(rank)) for _ in range(4))
        b = multiply(q, m)
        s = multiply(b, adjoint(b))
        slacks.append(scaled(1 / trace(s), s))

    signed, factors, clipped = [], [], []
    for i, (n, h) in enumerate(zip(normals, heights)):
        altitude = h - dot(n, points[i])
        signed.append(h / altitude)
        ratio = (1 - h) / altitude
        factors.append(ratio * (sqrt(ratio) + sqrt(1 + ratio)) ** 2)
        psi = spinor(tuple(-x for x in n))
        v = tuple(sqrt(2 / (1 - h)) * inner(x, psi) for x in frame)
        for j, value in enumerate(v):
            close(abs(value), sqrt(1 + 1 / ratio) if i == j else 1)
        z = tuple(value / abs(value) for value in v)
        clipped.append(z)
    close(sum(signed), 1)
    close(sum((1 - h) / (h - dot(n, x)) for h, n, x in
              zip(heights, normals, points)) * radius, 1 - radius)
    boundary = 1 - sqrt(3) / 2
    bound = 1 / sum(factors)
    if bound > boundary + TOL:
        raise AssertionError("Face bound exceeds the universal weight")
    for k, s in enumerate(slacks):
        close(trace(s), 1)
        matrix_close(multiply(s, gram), ((0,) * 4,) * 4)
        costs = []
        for i, z in enumerate(clipped):
            cost = inner(z, tuple(dot(row, z) for row in s))
            close(cost, s[i][i] / factors[i])
            costs.append(cost.real)
            if regular and k == 0:
                close(cost, boundary)
        close(dot(costs, factors) * bound, bound)
        if min(costs) > bound + TOL:
            raise AssertionError("Cheapest clipping exceeded the weighted mean")
    return min(signed) < -TOL


def main():
    rng = Random(20261203)
    check_boundary()
    print("PASS: boundary phases, correction labels and orthogonal bath signals")
    check_slice_and_threshold()
    print("PASS: pulse Grams and explicit four-phase tetrahedral simulator")
    check_support_and_readout(rng)
    print("PASS: attained support in 52 directions and local measurement blocks")
    tetrahedron = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))
    regular = tuple(unit(v) for v in tetrahedron)
    frames = [regular] + [tuple(unit(tuple(rng.gauss(0, 1) for _ in range(3)))
                                for _ in range(4)) for _ in range(48)]
    outside = 0
    for i, points in enumerate(frames):
        data = face_data(points)
        verify_sampler(points, data)
        outside += check_rounding(points, data, rng, regular=(i == 0))
    if not 0 < outside < len(frames) - 1:
        raise AssertionError("Need both interior and exterior origin examples")
    poles = ((0, 0, 1), (0, 0, -1))
    equator = ((1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0))
    verify_sampler(equator, ((.5, .5), poles, (0, 0), 0))
    verify_sampler((poles[0],) * 4, ((.5, .5), poles, (1, -1), 0))
    print("PASS: enumerated phase mixtures for 49 frames and 2 degenerate cases")
    print(f"PASS: inward clipping on 49 frames ({outside} exterior), 3 slacks each")
    print("PASS: regular equality and both spanning projector families")


if __name__ == "__main__":
    main()
