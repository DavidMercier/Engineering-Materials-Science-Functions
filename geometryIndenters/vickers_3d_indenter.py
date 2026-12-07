"""Vickers indenter geometry and optional 3D rendering."""

import numpy as np


def preCPFE_3d_Vickers_indenter(
    X_position=0, Y_position=0, Z_position=0, szFac=1, rotation_angle=0, plot=True
):
    """Build a Vickers pyramid mesh and, by default, render it.

    Position and size use the source's arbitrary length units; ``rotation_angle``
    is in degrees about the z axis. Returns ``(mesh, plot_handle)`` where mesh
    contains ``vertices`` and zero-based triangular ``faces``. Set ``plot=False``
    to obtain geometry without importing matplotlib.
    """
    half_angle = np.deg2rad(90 - 136 / 2)
    z = 1.5 * szFac
    y1 = z / np.tan(half_angle)
    x1 = y1
    y3 = -z / np.tan(half_angle)
    xy = np.array([[x1, y1], [-x1, y1], [y3, y3], [-y3, y3]], dtype=float)
    angle = np.deg2rad(rotation_angle)
    rotation = np.array([[np.cos(angle), -np.sin(angle)],
                         [np.sin(angle), np.cos(angle)]])
    xy = xy @ rotation.T
    xy += [X_position, Y_position]
    vertices = np.vstack((
        [X_position, Y_position, Z_position],
        np.column_stack((xy, np.full(4, Z_position + z))),
    ))
    faces = np.array([[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 1]], dtype=int)
    mesh = {"vertices": vertices, "faces": faces}
    handle = _render(mesh) if plot else None
    return mesh, handle


def _render(mesh):
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection

    axes = plt.axes(projection="3d")
    collection = Poly3DCollection(
        mesh["vertices"][mesh["faces"]], facecolor="w", alpha=0.75
    )
    axes.add_collection3d(collection)
    axes.auto_scale_xyz(*mesh["vertices"].T)
    axes.set_box_aspect((1, 1, 1))
    return collection


if __name__ == "__main__":
    preCPFE_3d_Vickers_indenter()
    import matplotlib.pyplot as plt

    plt.show()
