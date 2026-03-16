"""
Package sorting logic for Smarter Technology robotic automation factory.
"""

BULKY_VOLUME_THRESHOLD = 1_000_000
BULKY_DIMENSION_THRESHOLD = 150
HEAVY_MASS_THRESHOLD = 20


def sort(width: float, height: float, length: float, mass: float) -> str:
    """
    Determine which stack a package should be dispatched to.

    Args:
        width (float): Width of the package in cm
        height (float): Height of the package in cm
        length (float): Length of the package in cm
        mass (float): Mass of the package in kg

    Returns:
        str: One of ["STANDARD", "SPECIAL", "REJECTED"]
    """

    volume = width * height * length

    bulky = (
        volume >= BULKY_VOLUME_THRESHOLD
        or width >= BULKY_DIMENSION_THRESHOLD
        or height >= BULKY_DIMENSION_THRESHOLD
        or length >= BULKY_DIMENSION_THRESHOLD
    )

    heavy = mass >= HEAVY_MASS_THRESHOLD

    if bulky and heavy:
        return "REJECTED"
    elif bulky or heavy:
        return "SPECIAL"
    else:
        return "STANDARD"