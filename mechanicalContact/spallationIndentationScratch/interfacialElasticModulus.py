"""Calculate the interfacial elastic modulus."""


def interfacialElasticModulus(Ef=20, Es=100, *args):
    """Return the interface modulus in GPa from coating and substrate moduli."""
    print(Ef)
    print(Es)
    return (0.5 * ((1 / Ef) + (1 / Es))) ** -1
