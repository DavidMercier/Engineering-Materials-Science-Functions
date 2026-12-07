"""Berkovich indenter geometry and optional 3D rendering."""

import numpy as np


def preCPFE_3d_Berkovich_indenter(
    X_position=0, Y_position=0, Z_position=0, szFac=1, rotation_angle=0, plot=True
):
    """Build a Berkovich pyramid mesh and, by default, render it.

    Position and size use the source's arbitrary length units; ``rotation_angle``
    is in degrees about the z axis. Returns ``(mesh, plot_handle)`` where mesh
    contains ``vertices`` and zero-based triangular ``faces``. Set ``plot=False``
    to obtain geometry without importing matplotlib.
    """
    theta, alpha, gamma = np.deg2rad([65.3, 77, 30])
    z = 1.5 * szFac
    y1 = z * np.tan(alpha)
    y2 = -z * np.tan(theta)
    x2 = y2 / np.tan(gamma)
    xy = np.array([[0, y1], [x2, y2], [-x2, y2]], dtype=float)
    angle = np.deg2rad(rotation_angle)
    rotation = np.array([[np.cos(angle), -np.sin(angle)],
                         [np.sin(angle), np.cos(angle)]])
    xy = xy @ rotation.T
    xy += [X_position, Y_position]
    vertices = np.vstack((
        [X_position, Y_position, Z_position],
        np.column_stack((xy, np.full(3, Z_position + z))),
    ))
    faces = np.array([[0, 1, 2], [0, 2, 3], [0, 3, 1], [1, 2, 3]], dtype=int)
    mesh = {"vertices": vertices, "faces": faces}
    handle = _render(mesh, "w") if plot else None
    return mesh, handle


def _render(mesh, color):
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection

    axes = plt.axes(projection="3d")
    collection = Poly3DCollection(
        mesh["vertices"][mesh["faces"]], facecolor=color, alpha=0.75
    )
    axes.add_collection3d(collection)
    axes.auto_scale_xyz(*mesh["vertices"].T)
    axes.set_box_aspect((1, 1, 1))
    return collection


if __name__ == "__main__":
    preCPFE_3d_Berkovich_indenter()
    import matplotlib.pyplot as plt

    plt.show()
