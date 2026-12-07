"""Hashin longitudinal elastic-modulus estimate for a fiber composite."""


def Hashin_ElasticModulus(
    E_M=100,
    E_F=400,
    Poisson_M=0.3,
    Poisson_F=0.3,
    volumeFraction=0.3,
    *args,
):
    """Return the composite longitudinal Young's modulus (GPa)."""
    del args
    L_m = 1 - Poisson_M - 2 * Poisson_M**2
    L_f = 1 - Poisson_F - 2 * Poisson_F**2
    return (
        E_F * volumeFraction
        + E_M * (1 - volumeFraction)
        + 2
        * (Poisson_F - Poisson_M) ** 2
        * volumeFraction
        * (1 - Poisson_F)
        / (
            E_M * (1 - Poisson_M) * L_f
            + (L_m * (1 - volumeFraction) + (1 - Poisson_M) * E_F)
        )
    )
