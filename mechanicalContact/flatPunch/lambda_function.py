"""Solve the dimensionless lambda parameter for flat-punch indentation."""

try:
    from ._lambda_fit import lambda_fit as _lambda_solver
except ImportError:
    from _lambda_fit import lambda_fit as _lambda_solver


def lambda_fit(Esub=53, Eind=261, *args):
    """Return lambda for substrate and indenter Young's moduli in GPa."""
    return _lambda_solver(Esub, Eind)
