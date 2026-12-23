import numpy as np


def features(d):
    """Local equirectangular approximation, metres at 30 degrees north."""
    return np.column_stack(
        [
            (d.stop_lon - 31.25) * 111195 * np.cos(np.radians(30)),
            (d.stop_lat - 30.05) * 111195,
        ]
    )
