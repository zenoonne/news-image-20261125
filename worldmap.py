"""Simplified continent polygons for the "WHERE IT HAPPENED" panel.

Pure data plus a tiny equirectangular projection. No network, no randomness.
Coordinates are (longitude, latitude) degrees. Shapes are deliberately coarse
outlines, enough to read as continents at small size.
"""

# lon, lat vertices, traced coarsely clockwise.
CONTINENTS = {
    "north_america": [
        (-168, 65), (-160, 71), (-140, 70), (-125, 70), (-100, 73), (-80, 73),
        (-64, 60), (-55, 50), (-65, 45), (-70, 42), (-75, 35), (-81, 25),
        (-90, 29), (-97, 26), (-105, 23), (-113, 29), (-124, 40), (-125, 49),
        (-135, 58), (-150, 60), (-168, 65),
    ],
    "south_america": [
        (-81, 9), (-75, 10), (-60, 10), (-50, 0), (-35, -6), (-38, -13),
        (-48, -25), (-58, -35), (-62, -42), (-66, -55), (-72, -52), (-75, -45),
        (-71, -35), (-71, -20), (-80, -5), (-81, 9),
    ],
    "africa": [
        (-17, 15), (-10, 28), (0, 35), (10, 37), (25, 32), (35, 30), (43, 12),
        (51, 12), (42, -2), (40, -16), (35, -25), (25, -34), (18, -34),
        (12, -18), (8, 4), (-8, 5), (-17, 15),
    ],
    "eurasia": [
        (-10, 36), (-9, 44), (-5, 48), (-5, 58), (5, 62), (15, 70), (40, 68),
        (70, 73), (90, 75), (105, 78), (140, 73), (160, 70), (178, 66), (178, 60),
        (160, 58), (142, 52), (140, 45), (130, 42), (122, 40), (120, 32),
        (112, 22), (100, 12), (97, 8), (93, 20), (80, 8), (72, 20), (60, 25),
        (50, 30), (45, 40), (35, 36), (28, 37), (23, 40), (15, 38), (10, 44),
        (0, 43), (-9, 36), (-10, 36),
    ],
    "australia": [
        (113, -22), (114, -34), (130, -32), (140, -38), (150, -37), (154, -28),
        (146, -18), (142, -11), (132, -11), (130, -18), (122, -18), (113, -22),
    ],
}

# Story pins: number -> (longitude, latitude).
PINS = {
    1: (31.2, 30.0),     # Cairo / Giza
    2: (100.3, 40.9),    # Jiuquan, China (Shenzhou-24)
    3: (-74.0, 40.7),    # Brooklyn, New York
    4: (50.2, 26.6),     # Ras Tanura, Saudi Arabia
    5: (34.4, 31.5),     # Gaza
    6: (23.7, 38.0),     # Athens
    7: (6.1, 46.2),      # Geneva (fragrance makers)
    8: (90.4, 23.8),     # Dhaka
    9: (104.9, 11.6),    # Cambodia
    10: (160.0, -9.4),   # Honiara, Solomon Islands
    11: (-77.0, 38.9),   # Washington, DC
    12: (-122.0, 37.4),  # Santa Clara, California
    13: (-0.1, 51.5),    # London
}


def project(lon, lat, box):
    """Equirectangular projection into (left, top, right, bottom) box."""
    left, top, right, bottom = box
    x = left + (lon + 180.0) / 360.0 * (right - left)
    y = top + (90.0 - lat) / 180.0 * (bottom - top)
    return (x, y)


def draw_map(draw, box, fill, outline):
    """Draw all continents into box; return the box."""
    for poly in CONTINENTS.values():
        draw.polygon([project(lon, lat, box) for lon, lat in poly],
                     fill=fill, outline=outline)
    return box
