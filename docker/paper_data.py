"""Inputs taken from the source papers, and the values printed in the GRACE paper.

The inputs are copied from the three papers that GRACE rescores, not derived
back from the rounded columns of GRACE Table II.
"""

# SemNav (arXiv 2506.03516), Table 1, HM3D validation: method, SR %, SPL %.
SEMNAV = [
    ("ZSON", 25.5, 12.6),
    ("ESC", 39.2, 22.3),
    ("VLFM", 52.5, 30.4),
    ("VoroNav", 42.0, 26.0),
    ("L3MVN", 50.4, 23.1),
    ("TriHelper", 56.5, 25.3),
    ("MFNP", 58.3, 26.7),
    ("SemNav-G", 54.6, 34.3),
    ("SemNav", 54.9, 35.9),
]

# GravMAD (arXiv 2409.20154), 8 novel tasks: average success %, and
# Table 6, average task completion time in seconds.
GRAVMAD = [
    ("VoxPoser", 34.29, 448.01),
    ("Act3D", 17.83, 14.08),
    ("3D-Diff.", 29.38, 49.45),
    ("GravMAD", 62.92, 97.04),
]

# MoDE (arXiv 2412.12953), Table 8: CALVIN ABC->D average length (of 5),
# inference time in ms on an NVIDIA A6000.
MODE = [
    ("Diff-P-CNN", 1.35, 11.7),
    ("Diff-P-T", 1.13, 16.2),
    ("RoboFlam.", 2.47, 65.0),
    ("SuSIE", 2.69, 199.0),
    ("GR-1", 3.06, 12.6),
    ("MoDE", 4.01, 12.2),
]

# GRACE Table I: (A, r) and scores under Household, Warehouse, Disaster, Medical.
TABLE1 = {
    "M1": ((0.70, 1.0), (0.65, 0.58, 0.53, 0.53)),
    "M2": ((0.95, 1.1), (0.78, 0.60, 0.30, 0.00)),
    "M3": ((0.60, 0.3), (0.64, 0.73, 0.83, 0.83)),
}
# Models from first to third, per domain (cell colours of Table I).
TABLE1_RANKS = (
    ("M2", "M1", "M3"),
    ("M3", "M2", "M1"),
    ("M3", "M1", "M2"),
    ("M3", "M1", "M2"),
)

COLUMNS = ("A", "r", "SR", "SR/r", "WSum.3", "WSum.5", "WSum.7", "SPL",
           "GRACE_P", "GRACE_M", "GRACE_S")

# GRACE Table II, in the order of COLUMNS (None where the paper prints a dash).
TABLE2 = {
    "Habitat": {
        "ZSON": (0.26, 1.02, 0.26, 0.25, 0.76, 0.62, 0.47, 0.13, 0.34, 0.33, 0.38),
        "ESC": (0.39, 0.76, 0.39, 0.52, 0.82, 0.70, 0.57, 0.22, 0.48, 0.48, 0.57),
        "VLFM": (0.53, 0.73, 0.53, 0.72, 0.86, 0.76, 0.67, 0.30, 0.58, 0.58, 0.62),
        "VoroNav": (0.42, 0.62, 0.42, 0.68, 0.83, 0.71, 0.59, 0.26, 0.53, 0.53, 0.63),
        "L3MVN": (0.50, 1.18, 0.50, 0.43, 0.74, 0.68, 0.61, 0.23, 0.46, 0.44, 0.17),
        "TriHelper": (0.56, 1.23, 0.56, 0.46, 0.74, 0.69, 0.64, 0.25, 0.47, 0.44, 0.13),
        "MFNP": (0.58, 1.18, 0.58, 0.49, 0.77, 0.71, 0.66, 0.27, 0.49, 0.46, 0.17),
        "SemNav-G": (0.55, 0.59, 0.55, 0.92, 0.86, 0.77, 0.68, 0.34, 0.63, 0.63, 0.69),
        "SemNav": (0.55, 0.53, 0.55, 1.04, 0.86, 0.77, 0.68, 0.36, 0.64, 0.64, 0.72),
    },
    "RLBench": {
        "VoxPoser": (0.34, 6.12, 0.34, 0.06, 0.22, 0.25, 0.29, None, 0.05, 0.01, 0.00),
        "Act3D": (0.18, 0.19, 0.18, 0.93, 0.75, 0.59, 0.42, None, 0.30, 0.30, 0.51),
        "3D-Diff.": (0.29, 0.68, 0.29, 0.44, 0.79, 0.65, 0.51, None, 0.41, 0.41, 0.54),
        "GravMAD": (0.63, 1.32, 0.63, 0.47, 0.72, 0.69, 0.67, None, 0.46, 0.42, 0.07),
    },
    "CALVIN": {
        "Diff-P-CNN": (0.27, 0.81, 0.27, 0.33, 0.78, 0.64, 0.49, None, 0.37, 0.37, 0.48),
        "Diff-P-T": (0.23, 1.12, 0.23, 0.20, 0.69, 0.56, 0.42, None, 0.30, 0.29, 0.22),
        "RoboFlam.": (0.49, 4.51, 0.49, 0.11, 0.30, 0.36, 0.41, None, 0.09, 0.02, 0.00),
        "SuSIE": (0.54, 13.82, 0.54, 0.04, 0.21, 0.31, 0.40, None, 0.01, 0.00, 0.00),
        "GR-1": (0.61, 0.88, 0.61, 0.70, 0.88, 0.81, 0.73, None, 0.59, 0.59, 0.57),
        "MoDE": (0.80, 0.85, 0.80, 0.95, 0.94, 0.90, 0.86, None, 0.67, 0.67, 0.62),
    },
}

_SEM = ("SemNav", "SemNav-G", "VLFM")
_GRAV = ("GravMAD", "3D-Diff.", "Act3D")
_MODE = ("MoDE", "GR-1", "Diff-P-CNN")

# First, second and third per metric (cell colours of Table II).
TABLE2_RANKS = {
    "Habitat": {
        "SR": ("MFNP", "TriHelper", "SemNav"), "SR/r": _SEM, "WSum.3": _SEM,
        "WSum.5": _SEM, "WSum.7": _SEM, "SPL": _SEM, "GRACE_P": _SEM,
        "GRACE_M": _SEM, "GRACE_S": ("SemNav", "SemNav-G", "VoroNav"),
    },
    "RLBench": {
        "SR": ("GravMAD", "VoxPoser", "3D-Diff."),
        "SR/r": ("Act3D", "GravMAD", "3D-Diff."),
        "WSum.3": ("3D-Diff.", "Act3D", "GravMAD"),
        "WSum.5": _GRAV, "WSum.7": _GRAV, "GRACE_P": _GRAV, "GRACE_M": _GRAV,
        "GRACE_S": ("3D-Diff.", "Act3D", "GravMAD"),
    },
    "CALVIN": {
        "SR": ("MoDE", "GR-1", "SuSIE"), "SR/r": _MODE, "WSum.3": _MODE,
        "WSum.5": _MODE, "WSum.7": _MODE, "GRACE_P": _MODE, "GRACE_M": _MODE,
        "GRACE_S": _MODE,
    },
}

# GRACE Table III: RLBench rank-1 method, rows beta, columns tau.
BETAS = (0.5, 1.0, 2.0, 3.0)
TAUS = (0.0, 0.43, 2.0, 5.67)
TABLE3 = (
    ("GravMAD", "GravMAD", "GravMAD", "3D-Diff."),
    ("GravMAD", "GravMAD", "3D-Diff.", "3D-Diff."),
    ("3D-Diff.", "3D-Diff.", "3D-Diff.", "3D-Diff."),
    ("Act3D", "Act3D", "Act3D", "Act3D"),
)

# Section IV-B, Kendall rank correlations: block, metric, metric, value.
KENDALL = (
    ("Habitat", "SR", "GRACE_M", 0.33),
    ("RLBench", "SR", "GRACE_M", 0.33),
    ("CALVIN", "SR", "GRACE_M", 0.33),
    ("Habitat", "SPL", "GRACE_P", 0.83),
    ("Habitat", "SPL", "GRACE_S", 0.44),
)
