"""Critical thin-film cracking parameter."""


def Zcoeff_film(
    Ef=245,
    Es=180,
    nuf=0.3,
    nus=0.3,
    sigma_0=0.1,
    sigma_inf=2,
    Y=1,
    *args,
):
    """Return Z for the film-cracking equation (moduli/stresses in GPa)."""
    del args
    Ef_red = Ef / (1 - nuf**2)
    Es_red = Es / (1 - nus**2)
    # The source computes Dundurs parameters here but does not use them.
    sigma_f = sigma_0 + sigma_inf * (Es_red / Ef_red)
    return sigma_f / (Y * 3 ** (1 / 3))


__all__ = ["Zcoeff_film"]
