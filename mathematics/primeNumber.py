"""Prime-number distribution utility based on the original MATLAB script."""

import numpy as np


def primeNumber(N=200, plot=False):
    """Return primes through ``N`` and counts of primes strictly below each x.

    The returned tuple is ``(primes, x_values, prime_counts)``. ``plot=True``
    displays the original distribution and x/log(x) comparison; matplotlib is
    imported only for this explicit plotting request.
    """
    N = int(N)
    if N < 2:
        x_values = np.arange(1, max(N, 0) + 1)
        return np.array([], dtype=int), x_values, np.zeros(x_values.shape, dtype=int)

    is_prime = np.ones(N + 1, dtype=bool)
    is_prime[:2] = False
    for candidate in range(2, int(np.sqrt(N)) + 1):
        if is_prime[candidate]:
            is_prime[candidate * candidate :: candidate] = False
    primes = np.flatnonzero(is_prime)

    x_values = np.arange(1, N + 1)
    counts = np.searchsorted(primes, x_values, side="left")
    # The source script explicitly initializes PrSum(2) to 1.
    counts[x_values == 2] = 1

    if plot:
        import matplotlib.pyplot as plt

        plt.step(x_values, counts, where="post", color="black", linewidth=2,
                 label="Prime Numbers Distribution")
        x_over_log = np.full(x_values.shape, np.nan, dtype=float)
        x_over_log[1:] = x_values[1:] / np.log(x_values[1:])
        plt.plot(x_values, x_over_log, "-r", label="x/log(x)")
        plt.legend()
        plt.show()
    return primes, x_values, counts


if __name__ == "__main__":
    primeNumber(plot=True)
