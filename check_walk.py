"""Exact coefficient check for the scalar inequality in the walk proof.

Run with Python 3. No external packages are required. Polynomials are maps
from exponent tuples in the order a, B, R, y to integer coefficients.
"""

ONE = (0, 0, 0, 0)


class Polynomial(dict):
    def __add__(self, other):
        if isinstance(other, int):
            other = {ONE: other}
        result = Polynomial(self)
        for m, coefficient in other.items():
            result[m] = result.get(m, 0) + coefficient
        return result

    __radd__ = __add__

    def __neg__(self):
        return Polynomial((m, -v) for m, v in self.items())

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        if isinstance(other, int):
            return Polynomial((m, v * other) for m, v in self.items())
        result = Polynomial()
        for p, v in self.items():
            if v == 0:
                continue
            for q, w in other.items():
                m = tuple(j + k for j, k in zip(p, q))
                result[m] = result.get(m, 0) + v * w
        return result

    __rmul__ = __mul__


def numerator(upper, variables):
    a, B, R, y = variables
    L = a + 1
    C = B + R
    E = 1 + C
    A = a * E + C
    T = E * (1 + y)
    P = C + E * y if upper else C
    D = L * E * T + R * (T - P)
    D0 = L * E * E + R
    Z = B * T + (E - B) * P
    W = a * E * T + Z
    W0 = a * E * E + B * E + (E - B) * C
    U = W + 2 * R * (T - P)
    F = L * D * P * W0 * ((L + 1) * A * E * Z * W - C * (A + B) * U * U)
    G = (A + B) * D0 * C * (T - P) * (L + 1) * W * U * U
    return F * (L * E + R) * T * T - G * (
        (E * P - C * T) * (L * E + R) * T - E * R * P * P
    )


def verify():
    variables = [
        Polynomial({tuple(int(i == j) for j in range(4)): 1})
        for i in range(4)
    ]
    for upper, count in ((False, 7062), (True, 6445)):
        poly = numerator(upper, variables)
        nonzero = [v for v in poly.values() if v]
        negative = sum(v < 0 for v in nonzero)
        print("upper" if upper else "lower", len(nonzero), "nonzero,", negative, "negative")
        if len(nonzero) != count or negative:
            raise ArithmeticError("Coefficient check failed")


if __name__ == "__main__":
    verify()

